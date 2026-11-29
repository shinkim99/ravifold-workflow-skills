export const OPS_STATUS_POLL_MS = 30_000;

export function shouldPollOpsStatus(s: { hidden: boolean; inFlight: boolean; stopped: boolean }): boolean {
  return !s.stopped && !s.hidden && !s.inFlight;
}

export type OpsStatusFetchResult<T> = { ok: true; data: T } | { ok: false; error: unknown };

export interface OpsStatusPollIo<T> {
  isHidden: () => boolean;
  fetchStatus: () => Promise<T>;
  onResult: (result: OpsStatusFetchResult<T>) => void;
  // 주기 실행을 걸고, 해제 함수를 돌려준다(화면에서는 setInterval/clearInterval).
  every: (tick: () => void, ms: number) => () => void;
}

export interface OpsStatusPoll {
  // 첫 로드·수동 새로고침. 진행 중인 요청이 있어도 새로 부른다 -- 버튼 실행 직후의
  // 새로고침이 실행 전 상태를 받아 오면 안 된다.
  load(): Promise<void>;
  // 주기 틱. 불렀으면 true, 건너뛰었으면 false.
  tick(): boolean;
  // visibilitychange 핸들러. 다시 보이게 됐을 때 한 번 부른다(tick과 같은 조건).
  visibilityChanged(): boolean;
  stop(): void;
  readonly inFlight: boolean;
}

export function startOpsStatusPoll<T>(io: OpsStatusPollIo<T>, intervalMs = OPS_STATUS_POLL_MS): OpsStatusPoll {
  let latest = 0; // 마지막으로 시작한 요청 번호
  let inFlight = false;
  let stopped = false;

  function load(): Promise<void> {
    if (stopped) return Promise.resolve();
    const mine = ++latest;
    inFlight = true;
    // 요청은 지금 바로 보낸다(동기 예외도 실패로 받는다).
    return new Promise<T>((resolve) => resolve(io.fetchStatus()))
      .then(
        (data): OpsStatusFetchResult<T> => ({ ok: true, data }),
        (error): OpsStatusFetchResult<T> => ({ ok: false, error })
      )
      .then((result) => {
        if (mine !== latest) return;
        inFlight = false;
        if (!stopped) io.onResult(result);
      });
  }

  function tick(): boolean {
    if (!shouldPollOpsStatus({ hidden: io.isHidden(), inFlight, stopped })) return false;
    void load();
    return true;
  }

  const cancel = io.every(tick, intervalMs);

  return {
    load,
    tick,
    visibilityChanged: tick,
    stop() {
      stopped = true;
      cancel();
    },
    get inFlight() {
      return inFlight;
    },
  };
}

// '마지막 갱신' 표기. 서버가 상태를 실제로 조회한 시각(OpsStatus.observedAt)을 쓴다 --
// 화면이 응답을 받은 시각을 쓰면 캐시된 값도 방금 갱신된 것처럼 보인다.
export function lastUpdatedLabel(observedAt: string | null | undefined): string {
  const d = observedAt ? new Date(observedAt) : null;
  if (!d || Number.isNaN(d.getTime())) return "마지막 갱신 미확인";
  const hh = String(d.getHours()).padStart(2, "0");
  const mm = String(d.getMinutes()).padStart(2, "0");
  const ss = String(d.getSeconds()).padStart(2, "0");
  return `마지막 갱신 ${hh}:${mm}:${ss}`;
}
