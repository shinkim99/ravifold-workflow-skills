import { test } from "node:test";
import assert from "node:assert/strict";

import { OPS_STATUS_TTL_MS, createObservedCache, invalidateAfter } from "./opsStatusCache.ts";
import {
  OPS_STATUS_POLL_MS,
  lastUpdatedLabel,
  shouldPollOpsStatus,
  startOpsStatusPoll,
  type OpsStatusFetchResult,
} from "./opsStatusPoll.ts";

const T0 = Date.parse("2026-09-28T03:00:00.000Z");

function deferred<T>() {
  let resolve!: (v: T) => void;
  let reject!: (e: unknown) => void;
  const promise = new Promise<T>((res, rej) => {
    resolve = res;
    reject = rej;
  });
  return { promise, resolve, reject };
}

/** 부를 때마다 번호를 올려 돌려주는 조회 함수 + 가짜 시계. */
function countingLoader() {
  const clock = { t: T0 };
  let calls = 0;
  const load = async () => ++calls;
  return { clock, load, now: () => clock.t, calls: () => calls };
}

// ── 서버 캐시 ────────────────────────────────────────────────────────────────

test("TTL은 15초이고 화면 폴링(30초)보다 짧다", () => {
  assert.equal(OPS_STATUS_TTL_MS, 15_000);
  assert.equal(OPS_STATUS_POLL_MS, 30_000);
  assert.ok(OPS_STATUS_TTL_MS < OPS_STATUS_POLL_MS);
});

test("TTL 안에서 재호출하면 조회하지 않고, 지나면 다시 조회한다", async () => {
  const l = countingLoader();
  const cache = createObservedCache(l.load, { now: l.now });

  const first = await cache.read();
  assert.equal(first.data, 1);
  assert.equal(first.observedAt, new Date(T0).toISOString());

  l.clock.t = T0 + OPS_STATUS_TTL_MS - 1;
  const again = await cache.read();
  assert.equal(l.calls(), 1, "TTL 안에서 조회가 다시 돌았다");
  assert.equal(again.data, 1);
  assert.equal(again.observedAt, first.observedAt, "캐시된 값의 조회 시각은 처음 조회 시각이다");

  l.clock.t = T0 + OPS_STATUS_TTL_MS;
  const fresh = await cache.read();
  assert.equal(l.calls(), 2);
  assert.equal(fresh.data, 2);
  assert.equal(fresh.observedAt, new Date(T0 + OPS_STATUS_TTL_MS).toISOString());
});

test("동시 호출은 조회 한 번으로 합친다", async () => {
  const d = deferred<string>();
  let calls = 0;
  const cache = createObservedCache(() => {
    calls++;
    return d.promise;
  });

  const a = cache.read();
  const b = cache.read();
  const c = cache.read();
  await Promise.resolve();
  assert.equal(calls, 1, "진행 중인 조회가 있는데 또 조회했다");
  assert.equal(a, b, "같은 Promise를 돌려주지 않았다");
  assert.equal(b, c);

  d.resolve("status");
  const [ra, rb] = await Promise.all([a, b]);
  assert.equal(ra.data, "status");
  assert.equal(ra, rb);
  await cache.read();
  assert.equal(calls, 1, "끝난 뒤 TTL 안의 호출이 다시 조회했다");
});

test("실패는 저장하지 않는다 -- 기다리던 호출은 모두 실패를 받고, 다음 호출은 다시 조회한다", async () => {
  let calls = 0;
  const cache = createObservedCache(async () => {
    calls++;
    if (calls === 1) throw new Error("PowerShell timeout");
    return "ok";
  });

  const a = cache.read();
  const b = cache.read();
  await assert.rejects(a, /PowerShell timeout/);
  await assert.rejects(b, /PowerShell timeout/);
  assert.equal((await cache.read()).data, "ok");
  assert.equal(calls, 2);
});

test("재시작 뒤에는 무효화된다 -- 성공해도, 실패해도", async () => {
  const l = countingLoader();
  const cache = createObservedCache(l.load, { now: l.now });
  await cache.read();

  const restarted = await invalidateAfter(cache, async () => ({ action: "watcher-restart", exitCode: 0 }));
  assert.equal(restarted.exitCode, 0, "동작 결과를 그대로 돌려줘야 한다");
  assert.equal((await cache.read()).data, 2, "재시작 뒤 TTL 안인데 옛 값을 냈다");

  await assert.rejects(
    invalidateAfter(cache, async () => {
      throw new Error("queue-runner-restart 실패");
    }),
    /queue-runner-restart 실패/
  );
  assert.equal((await cache.read()).data, 3, "실패한 재시작 뒤에도 옛 값을 냈다");
  assert.equal(l.calls(), 3);
});

test("재시작 도중에 시작된 조회는 끝나도 저장되지 않는다(재시작 전 상태일 수 있다)", async () => {
  const pending = [deferred<string>(), deferred<string>()];
  let calls = 0;
  const cache = createObservedCache(() => pending[calls++].promise);

  const during = cache.read(); // 재시작 도중에 들어온 폴링
  cache.invalidate(); // 재시작이 끝났다
  const after = cache.read();
  assert.notEqual(during, after, "무효화 뒤 호출이 옛 조회에 합쳐졌다");
  assert.equal(calls, 2);

  pending[0].resolve("before-restart");
  assert.equal((await during).data, "before-restart", "원래 기다리던 호출자는 그 결과를 받는다");
  pending[1].resolve("after-restart");
  assert.equal((await after).data, "after-restart");
  assert.equal((await cache.read()).data, "after-restart");
  assert.equal(calls, 2);
});

test("늦게 끝난 옛 조회가 무효화 뒤의 저장값을 덮지 않는다", async () => {
  const pending = [deferred<string>(), deferred<string>()];
  let calls = 0;
  const cache = createObservedCache(() => pending[calls++].promise);

  const old = cache.read();
  cache.invalidate();
  const next = cache.read();
  pending[1].resolve("after-restart");
  await next;
  pending[0].resolve("before-restart");
  await old;
  assert.equal((await cache.read()).data, "after-restart");
  assert.equal(calls, 2);
});

// ── 화면 폴링 ────────────────────────────────────────────────────────────────

function fakePollIo<T>(opts: { hidden?: boolean } = {}) {
  const state = { hidden: opts.hidden ?? false, cancelled: false, intervalMs: 0 };
  const results: OpsStatusFetchResult<T>[] = [];
  const requests: ReturnType<typeof deferred<T>>[] = [];
  let tick: (() => void) | null = null;
  const io = {
    isHidden: () => state.hidden,
    fetchStatus: () => {
      const d = deferred<T>();
      requests.push(d);
      return d.promise;
    },
    onResult: (r: OpsStatusFetchResult<T>) => {
      results.push(r);
    },
    every: (fn: () => void, ms: number) => {
      tick = fn;
      state.intervalMs = ms;
      return () => {
        state.cancelled = true;
      };
    },
  };
  return { io, state, results, requests, fire: () => tick?.() };
}

/** 대기 중인 then 체인을 다 흘려 보낸다. */
async function flush() {
  for (let i = 0; i < 5; i++) await Promise.resolve();
}

test("shouldPollOpsStatus: 보이고, 앞 요청이 끝났고, 멈추지 않았을 때만 부른다", () => {
  assert.equal(shouldPollOpsStatus({ hidden: false, inFlight: false, stopped: false }), true);
  assert.equal(shouldPollOpsStatus({ hidden: true, inFlight: false, stopped: false }), false);
  assert.equal(shouldPollOpsStatus({ hidden: false, inFlight: true, stopped: false }), false);
  assert.equal(shouldPollOpsStatus({ hidden: false, inFlight: false, stopped: true }), false);
});

test("폴링은 30초 주기로 걸리고, 틱마다 조회한다", async () => {
  const f = fakePollIo<string>();
  startOpsStatusPoll(f.io);
  assert.equal(f.state.intervalMs, OPS_STATUS_POLL_MS);

  f.fire();
  assert.equal(f.requests.length, 1);
  f.requests[0].resolve("s1");
  await flush();
  assert.deepEqual(f.results, [{ ok: true, data: "s1" }]);

  f.fire();
  assert.equal(f.requests.length, 2);
});

test("폴링 함수는 가려진 탭(document.hidden)에서 건너뛰고, 다시 보이면 곧바로 부른다", async () => {
  const f = fakePollIo<string>({ hidden: true });
  const poll = startOpsStatusPoll(f.io);

  f.fire();
  f.fire();
  assert.equal(f.requests.length, 0, "가려진 탭에서 조회했다");
  assert.equal(poll.visibilityChanged(), false, "아직 가려져 있는데 불렀다");

  f.state.hidden = false;
  assert.equal(poll.visibilityChanged(), true);
  assert.equal(f.requests.length, 1);
});

test("폴링 함수는 앞 요청이 진행 중이면 건너뛴다", async () => {
  const f = fakePollIo<string>();
  const poll = startOpsStatusPoll(f.io);

  assert.equal(poll.tick(), true);
  assert.equal(poll.inFlight, true);
  assert.equal(poll.tick(), false, "앞 요청이 안 끝났는데 또 불렀다");
  f.fire();
  assert.equal(f.requests.length, 1);

  f.requests[0].reject(new Error("/api/ops 500"));
  await flush();
  assert.equal(poll.inFlight, false, "실패한 요청도 끝난 것으로 쳐야 한다");
  assert.equal(f.results.length, 1);
  assert.equal(f.results[0].ok, false);
  assert.equal(poll.tick(), true);
});

test("수동 새로고침은 진행 중인 폴링을 기다리지 않고 새로 부르며, 늦게 온 옛 응답은 버린다", async () => {
  const f = fakePollIo<string>();
  const poll = startOpsStatusPoll(f.io);

  poll.tick(); // 버튼 누르기 전 폴링
  const manual = poll.load(); // 버튼 실행 직후 새로고침
  assert.equal(f.requests.length, 2);

  f.requests[1].resolve("after-action");
  await manual;
  f.requests[0].resolve("before-action");
  await flush();
  assert.deepEqual(f.results, [{ ok: true, data: "after-action" }], "옛 응답이 새 응답을 덮었다");
  assert.equal(poll.inFlight, false);
});

test("unmount(stop) 뒤에는 타이머가 풀리고, 틱도 늦은 응답 반영도 없다", async () => {
  const f = fakePollIo<string>();
  const poll = startOpsStatusPoll(f.io);

  poll.tick();
  poll.stop();
  assert.equal(f.state.cancelled, true, "타이머를 풀지 않았다");
  f.requests[0].resolve("late");
  await flush();
  assert.deepEqual(f.results, [], "unmount 뒤에 상태를 바꿨다");

  assert.equal(poll.tick(), false);
  await poll.load();
  assert.equal(f.requests.length, 1, "unmount 뒤에 조회했다");
});

test("'마지막 갱신'은 서버 observedAt을 로컬 시각으로 적고, 없으면 미확인이다", () => {
  const iso = "2026-09-28T03:04:05.000Z";
  const d = new Date(iso);
  const pad = (n: number) => String(n).padStart(2, "0");
  assert.equal(lastUpdatedLabel(iso), `마지막 갱신 ${pad(d.getHours())}:${pad(d.getMinutes())}:${pad(d.getSeconds())}`);
  assert.equal(lastUpdatedLabel(null), "마지막 갱신 미확인");
  assert.equal(lastUpdatedLabel(undefined), "마지막 갱신 미확인");
  assert.equal(lastUpdatedLabel("not-a-date"), "마지막 갱신 미확인");
});
