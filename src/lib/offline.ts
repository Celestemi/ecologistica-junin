import type { ActiveRoute } from "../types";

const DB = "eco-driver-offline-v1";
const STORE = "records";

type RecordValue = { key: string; value: unknown };
export type PendingDelivery = {
  id: string;
  userId: number;
  orderCode: string;
  deliveredAt: string;
  attempts: number;
  lastError?: string;
  evidence?: string;
};

function key(userId: number, name: string) { return `${userId}:${name}`; }

function database(): Promise<IDBDatabase> {
  return new Promise<IDBDatabase>((resolve, reject) => {
    const request = indexedDB.open(DB, 1);
    request.onupgradeneeded = () => request.result.createObjectStore(STORE, { keyPath: "key" });
    request.onsuccess = () => resolve(request.result);
    request.onerror = () => reject(request.error ?? new Error("No se pudo acceder al almacenamiento local."));
  });
}

async function get<T>(recordKey: string): Promise<T | null> {
  const db = await database();
  return new Promise<T | null>((resolve, reject) => {
    const tx = db.transaction(STORE, "readonly");
    const request = tx.objectStore(STORE).get(recordKey);
    request.onsuccess = () => resolve((request.result as RecordValue | undefined)?.value as T ?? null);
    request.onerror = () => reject(request.error ?? new Error("No se pudo acceder al almacenamiento local."));
  }).finally(() => db.close());
}

async function put(recordKey: string, value: unknown): Promise<void> {
  const db = await database();
  return new Promise<void>((resolve, reject) => {
    const tx = db.transaction(STORE, "readwrite");
    tx.objectStore(STORE).put({ key: recordKey, value });
    tx.oncomplete = () => resolve();
    tx.onerror = () => reject(tx.error ?? new Error("No se pudo completar la transacción local."));
  }).finally(() => db.close());
}

export async function cacheRoute(userId: number, route: ActiveRoute): Promise<void> {
  await put(key(userId, "route"), route);
}
export async function cacheValue(userId: number, name: string, value: unknown): Promise<void> { await put(key(userId, name), value); }
export async function cachedValue<T>(userId: number, name: string): Promise<T | null> { return get<T>(key(userId, name)); }
export async function cachedRoute(userId: number): Promise<ActiveRoute | null> { return get<ActiveRoute>(key(userId, "route")); }
export async function pendingDeliveries(userId: number): Promise<PendingDelivery[]> { return (await get<PendingDelivery[]>(key(userId, "deliveries"))) ?? []; }
export async function enqueueDelivery(item: PendingDelivery): Promise<void> {
  await mutate<PendingDelivery[]>(key(item.userId, "deliveries"), [], (items) =>
    items.some((current) => current.id === item.id || current.orderCode === item.orderCode) ? items : [...items, item]);
}
export async function replacePendingDeliveries(userId: number, items: PendingDelivery[]): Promise<void> { await put(key(userId, "deliveries"), items); }
export async function settleDelivery(userId: number, operationId: string, failure?: string): Promise<void> {
  await mutate<PendingDelivery[]>(key(userId, "deliveries"), [], (items) => failure === undefined
    ? items.filter((item) => item.id !== operationId)
    : items.map((item) => item.id === operationId ? { ...item, attempts: item.attempts + 1, lastError: failure } : item));
}
export async function completedDeliveryCodes(userId: number): Promise<string[]> { return (await get<string[]>(key(userId, "completed"))) ?? []; }
export async function markDeliveryCompleted(userId: number, orderCode: string): Promise<void> {
  await mutate<string[]>(key(userId, "completed"), [], (codes) => codes.includes(orderCode) ? codes : [...codes, orderCode]);
}

async function mutate<T>(recordKey: string, fallback: T, change: (value: T) => T): Promise<void> {
  const db = await database();
  return new Promise<void>((resolve, reject) => {
    const tx = db.transaction(STORE, "readwrite");
    const store = tx.objectStore(STORE);
    const request = store.get(recordKey);
    request.onsuccess = () => store.put({ key: recordKey, value: change(request.result?.value ?? fallback) });
    tx.oncomplete = () => resolve();
    tx.onerror = () => reject(tx.error ?? new Error("No se pudo completar la transacción local."));
    tx.onabort = () => reject(tx.error ?? new Error("No se pudo guardar la operación local."));
  }).finally(() => db.close());
}
export async function clearOfflineData(): Promise<void> {
  const db = await database();
  await new Promise<void>((resolve, reject) => { const tx = db.transaction(STORE, "readwrite"); tx.objectStore(STORE).clear(); tx.oncomplete = () => resolve(); tx.onerror = () => reject(tx.error ?? new Error("No se pudo completar la transacción local.")); });
  db.close();
}
