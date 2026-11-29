const schema = 'local-measurements/1';
const storeName = 'measurements';

export function openLibrary(name) {
  return new Promise((resolve, reject) => {
    const opener = indexedDB.open(name, 1);
    opener.onupgradeneeded = () => opener.result.createObjectStore(storeName, { keyPath: 'id' });
    opener.onsuccess = () => resolve(opener.result);
    opener.onerror = () => reject(opener.error);
  });
}

function validate(rows) {
  if (!Array.isArray(rows)) throw new TypeError('Records must be an array');
  const seen = new Set();
  return rows.map(({ id, family, label, favorite }) => {
    if (![id, family, label].every(value => typeof value === 'string' && value.trim()) ||
        typeof favorite !== 'boolean' || seen.has(id)) {
      throw new TypeError('Invalid record or repeated id');
    }
    seen.add(id);
    return { id, family, label, favorite };
  });
}

export function saveRecords(db, records) {
  const rows = validate(records);
  return new Promise((resolve, reject) => {
    const transaction = db.transaction(storeName, 'readwrite');
    const store = transaction.objectStore(storeName);
    transaction.oncomplete = () => resolve(rows.length);
    transaction.onabort = () => reject(transaction.error);
    for (const row of rows) store.put(row);
  });
}

export function readRecords(db) {
  return new Promise((resolve, reject) => {
    const request = db.transaction(storeName).objectStore(storeName).getAll();
    request.onsuccess = () => resolve(request.result);
    request.onerror = () => reject(request.error);
  });
}

export async function exportRecords(db) {
  return JSON.stringify({ schema, records: await readRecords(db) });
}

export async function importRecords(db, json) {
  const input = JSON.parse(json);
  if (input?.schema !== schema) throw new TypeError('Unsupported export schema');
  return await saveRecords(db, input.records);
}
