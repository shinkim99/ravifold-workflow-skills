export function viewport(domainByMode) {
  const domains = new Map(Object.entries(domainByMode).map(([mode, domain]) => [mode, [...domain]]));
  const active = new Map();
  for (const [mode, domain] of domains) {
    const span = domain[1] - domain[0];
    if (domain.length !== 2 || !domain.every(Number.isFinite) || !Number.isFinite(span) || span <= 0) {
      throw new RangeError(`Invalid domain for ${mode}`);
    }
    active.set(mode, [...domain]);
  }

  function read(mode) {
    if (!active.has(mode)) throw new RangeError(`Unknown mode ${mode}`);
    return [...active.get(mode)];
  }

  function set(mode, start, width) {
    const [min, max] = domains.get(mode);
    const low = Math.min(max - width, Math.max(min, start));
    active.set(mode, [low, Math.min(max, low + width)]);
    return read(mode);
  }

  return {
    read,
    zoom(mode, factor, center) {
      if (!Number.isFinite(factor) || factor <= 0 || !Number.isFinite(center)) {
        throw new RangeError('Zoom requires a positive factor and finite center');
      }
      const [low, high] = read(mode);
      const [min, max] = domains.get(mode);
      const full = max - min;
      const visible = high - low;
      const width = Math.max(full / 1000, Math.min(full, visible / factor));
      const anchor = Math.max(low, Math.min(center, high));
      return set(mode, anchor - width * ((anchor - low) / visible), width);
    },
    pan(mode, delta) {
      if (!Number.isFinite(delta)) throw new RangeError('Pan requires a finite delta');
      const [low, high] = read(mode);
      return set(mode, low + delta, high - low);
    },
    reset(mode) {
      read(mode);
      active.set(mode, [...domains.get(mode)]);
      return read(mode);
    },
  };
}
