export const OPS_STATUS_TTL_MS = 15_000;

export interface ObservedValue<T> {
  data: T;
  // 조회를 시작한 시각(ISO). 값이 이 시각보다 오래됐을 수는 없다 -- 끝난 시각을
  // 쓰면 조회가 길었을 때 실제보다 신선하게 읽힌다.
  observedAt: string;
}

export interface ObservedCache<T> {
  read(): Promise<ObservedValue<T>>;
  invalidate(): void;
}

export interface ObservedCacheOptions {
  ttlMs?: number;
  now?: () => number;
}

export function createObservedCache<T>(
  load: () => Promise<T>,
  { ttlMs = OPS_STATUS_TTL_MS, now = Date.now }: ObservedCacheOptions = {}
): ObservedCache<T> {
  let stored: { value: ObservedValue<T>; storedAt: number } | null = null;
  let inflight: Promise<ObservedValue<T>> | null = null;
  // invalidate()마다 올라간다. 조회가 끝났을 때 시작 시점의 세대와 다르면 저장하지 않는다.
  let generation = 0;

  function read(): Promise<ObservedValue<T>> {
    if (stored && now() - stored.storedAt < ttlMs) return Promise.resolve(stored.value);
    if (inflight) return inflight;

    const startedIn = generation;
    const observedAt = new Date(now()).toISOString();
    // 조회는 지금 바로 시작한다(동기 예외도 거부로 받는다) -- read()가 돌아왔을 때 이미 진행 중이다.
    const request: Promise<ObservedValue<T>> = new Promise<T>((resolve) => resolve(load()))
      .then((data) => {
        const value = { data, observedAt };
        if (startedIn === generation) stored = { value, storedAt: now() };
        return value;
      })
      .finally(() => {
        if (inflight === request) inflight = null;
      });
    inflight = request;
    return request;
  }

  function invalidate(): void {
    generation += 1;
    stored = null;
    // 진행 중이던 조회는 원래 기다리던 호출자에게만 간다. 무효화 뒤의 호출은 새로 조회한다.
    inflight = null;
  }

  return { read, invalidate };
}

// 상태를 바꾸는 동작(재시작 등)을 돌리고, 성공·실패와 무관하게 끝난 뒤 캐시를 버린다.
// 동작 전에 버리지 않는 이유: 동작 도중에 들어온 조회가 중간 상태를 다시 채울 수 있다.
export async function invalidateAfter<R>(cache: Pick<ObservedCache<unknown>, "invalidate">, run: () => Promise<R>): Promise<R> {
  try {
    return await run();
  } finally {
    cache.invalidate();
  }
}
