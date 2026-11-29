import { loadSession, clearSession, type SessionUser } from "./lib/session";
import type {
  ActiveRoute,
  Depot,
  Order,
  OrderTracking,
  OperationalIndicators,
  PublicOrderTracking,
  RouteOptimization,
  Vehicle,
} from "./types";

export class ApiError extends Error {
  readonly status: number;

  constructor(message: string, status: number) {
    super(message);
    this.status = status;
  }
}

function withAuth(init?: RequestInit): RequestInit {
  const headers = new Headers(init?.headers);
  const session = loadSession();
  if (session && !headers.has("Authorization")) {
    headers.set("Authorization", `Bearer ${session.token}`);
  }
  return { ...init, headers };
}

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(path, withAuth(init));
  if (response.status === 401 && loadSession()) {
    clearSession(true);
    const pathName = window.location.pathname;
    if (!pathName.startsWith("/ingresar") && !pathName.startsWith("/seguimiento")) {
      window.location.assign("/ingresar");
    }
  }
  if (!response.ok) {
    let detail = response.statusText;
    try {
      const body = (await response.json()) as { detail?: unknown };
      if (typeof body.detail === "string") {
        detail = body.detail;
      } else if (body.detail && typeof body.detail === "object") {
        const issue = body.detail as { mensaje?: string; detalle?: unknown[]; violaciones?: { mensaje?: string }[] };
        const messages = [issue.mensaje, ...(issue.detalle ?? []).filter((item): item is string => typeof item === "string"),
          ...(issue.violaciones ?? []).map((item) => item.mensaje)].filter(Boolean);
        if (messages.length) detail = [...new Set(messages)].join(" ");
      }
    } catch {
      detail = response.statusText;
    }
    if (response.status === 403) {
      throw new ApiError(detail || "No tienes permiso para esta acción.", 403);
    }
    throw new ApiError(detail || "No se pudo completar la solicitud.", response.status);
  }
  return (await response.json()) as T;
}

export function fetchOrders(fecha?: string): Promise<Order[]> {
  return request<Order[]>(`/api/v1/pedidos${fecha ? `?fecha=${encodeURIComponent(fecha)}` : ""}`);
}

export function fetchVehicles(todos = false): Promise<Vehicle[]> {
  return request<Vehicle[]>(`/api/v1/vehiculos${todos ? "?todos=true" : ""}`);
}

export function assignOrderVehicle(pedidoId: number, vehicleId: number | null): Promise<Order> {
  return request<Order>(`/api/v1/pedidos/${pedidoId}/vehiculo`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ vehiculo_asignado_id: vehicleId }),
  });
}

export type VehicleHistory = {
  id: number;
  activo: boolean;
  estado_anterior: string | null;
  estado_nuevo: string | null;
  motivo: string | null;
  detalle: string;
  correo: string;
  creado_en: string;
};

export type ImportRow = {
  linea: number;
  codigo_pedido: string;
  cliente_nombre: string;
  direccion_referencia: string;
  peso_kg: number | null;
  hora_inicio: string;
  hora_fin: string;
  lat: number | null;
  lon: number | null;
  altitud_msnm: number | null;
  resultado: "aceptado" | "rechazado" | "pendiente_punto";
  motivo: string | null;
  campo: string | null;
  pedido_id: number | null;
};

export type ImportReport = {
  fecha: string;
  aceptados: number;
  rechazados: number;
  pendientes_punto: number;
  total_filas: number;
  resumen: string;
  filas: ImportRow[];
};

export type DayOrders = {
  fecha: string;
  pedidos: Order[];
  total_pedidos: number;
  offset: number;
  limite: number;
  hay_mas: boolean;
};

export function fetchDay(fecha: string, offset = 0, limit = 100): Promise<DayOrders> {
  return request<DayOrders>(`/api/v1/jornadas/${fecha}?offset=${offset}&limite=${limit}`);
}

export function importDay(
  fecha: string,
  payload: { csv?: string; xlsx_base64?: string },
): Promise<ImportReport> {
  return request<ImportReport>(`/api/v1/jornadas/${fecha}/importar`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export function createOrder(body: Record<string, unknown>): Promise<Order> {
  return request<Order>("/api/v1/pedidos", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
}

export function updateOrderWindow(
  pedidoId: number,
  body: { ventana_inicio: string; ventana_fin: string },
): Promise<Order> {
  return request<Order>(`/api/v1/pedidos/${pedidoId}`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
}

export function updateOrderLocation(
  pedidoId: number,
  body: { lat: number; lon: number; altitud_msnm?: number },
): Promise<Order> {
  return request<Order>(`/api/v1/pedidos/${pedidoId}/ubicacion`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
}

export function fetchFleet(): Promise<Vehicle[]> {
  return request<Vehicle[]>("/api/v1/flota");
}

export function createVehicle(body: Record<string, unknown>): Promise<Vehicle> {
  return request<Vehicle>("/api/v1/flota", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
}

export function updateVehicle(id: number, body: Record<string, unknown>): Promise<Vehicle> {
  return request<Vehicle>(`/api/v1/flota/${id}`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
}

export function fetchVehicleHistory(id: number, limit?: number, beforeId?: number): Promise<VehicleHistory[]> {
  const query = new URLSearchParams();
  if (limit !== undefined) query.set("limite", String(limit));
  if (beforeId !== undefined) query.set("antes_de", String(beforeId));
  const suffix = query.size ? `?${query.toString()}` : "";
  return request<VehicleHistory[]>(`/api/v1/flota/${id}/historial${suffix}`);
}

export type PlateRestrictionRule = {
  id: number;
  ultimo_digito: number;
  dias_semana: number[];
};

export type PlateRestrictionConfig = {
  id: number;
  ambito: string;
  etiqueta_validacion: string;
  validada_normativamente: boolean;
  activa: boolean;
  referencia_normativa: string | null;
  reglas: PlateRestrictionRule[];
  advertencia: string;
};

export type PlateRestrictionHistory = {
  id: number;
  correo: string;
  detalle: string;
  creado_en: string;
};

export function fetchPlateRestrictionConfig(): Promise<PlateRestrictionConfig> {
  return request<PlateRestrictionConfig>("/api/v1/restricciones-placa");
}

export function updatePlateRestrictionConfig(
  body: Record<string, unknown>,
): Promise<PlateRestrictionConfig> {
  return request<PlateRestrictionConfig>("/api/v1/restricciones-placa", {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
}

export function fetchPlateRestrictionHistory(limit?: number, beforeId?: number): Promise<PlateRestrictionHistory[]> {
  const query = new URLSearchParams();
  if (limit !== undefined) query.set("limite", String(limit));
  if (beforeId !== undefined) query.set("antes_de", String(beforeId));
  const suffix = query.size ? `?${query.toString()}` : "";
  return request<PlateRestrictionHistory[]>(`/api/v1/restricciones-placa/historial${suffix}`);
}

export function fetchDepots(): Promise<Depot[]> {
  return request<Depot[]>("/api/v1/depositos");
}

export function fetchTracking(orderCode: string): Promise<OrderTracking> {
  return request<OrderTracking>(`/api/v1/seguimiento/${encodeURIComponent(orderCode)}`);
}

export function fetchPublicTracking(token: string): Promise<PublicOrderTracking> {
  return fetch(`/api/v1/seguimiento/publico/${encodeURIComponent(token)}`).then(async (response) => {
    if (!response.ok) {
      let detail = "Enlace de seguimiento inválido.";
      try {
        const body = (await response.json()) as { detail?: string };
        if (body.detail) {
          detail = body.detail;
        }
      } catch {
        /* respuesta vacía */
      }
      throw new ApiError(detail, response.status);
    }
    return (await response.json()) as PublicOrderTracking;
  });
}

export async function fetchPublishedRoute(fecha?: string): Promise<RouteOptimization | null> {
  try {
    return await request<RouteOptimization>(`/api/v1/rutas/mapa${fecha ? `?fecha=${encodeURIComponent(fecha)}` : ""}`);
  } catch (error) {
    if (error instanceof ApiError && error.status === 404) {
      return null;
    }
    throw error;
  }
}

export function fetchOperationalIndicators(start: string, end: string, signal?: AbortSignal): Promise<OperationalIndicators> {
  return request<OperationalIndicators>(`/api/v1/indicadores?fecha_inicio=${encodeURIComponent(start)}&fecha_fin=${encodeURIComponent(end)}`, { signal });
}

export function fetchActiveRoute(plate?: string): Promise<ActiveRoute> {
  const query = plate ? `?placa=${encodeURIComponent(plate)}` : "";
  return request<ActiveRoute>(`/api/v1/rutas/activas${query}`);
}

export function confirmDelivery(
  orderCode: string,
  body: { operation_id: string; delivered_at: string; comprobante_data_url?: string },
): Promise<Order> {
  return request<Order>(`/api/v1/pedidos/${encodeURIComponent(orderCode)}/entrega`, {
    method: "POST",
    headers: { "Content-Type": "application/json", "Idempotency-Key": body.operation_id },
    body: JSON.stringify(body),
  });
}

export function optimizeRoutes(fecha?: string): Promise<RouteOptimization> {
  return request<RouteOptimization>(`/api/v1/optimizar-rutas${fecha ? `?fecha=${encodeURIComponent(fecha)}` : ""}`, { method: "POST" });
}

export function reportBreakdown(vehiculo_id: number, fecha: string, motivo: string): Promise<{ mensaje: string }> {
  return request("/api/v1/incidentes/averia", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ vehiculo_id, fecha, motivo }) });
}

export type LoginResult = {
  access_token: string;
  token_type: string;
  usuario: SessionUser;
};

export type DriverAccount = SessionUser & { vehiculo_id: number | null };
export function fetchDrivers(): Promise<DriverAccount[]> { return request("/api/v1/conductores"); }
export function assignDriver(id: number, vehiculo_id: number | null): Promise<DriverAccount> {
  return request(`/api/v1/conductores/${id}/vehiculo`, { method: "PATCH", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ vehiculo_id }) });
}

export async function downloadRouteSheet(plate: string, day: string): Promise<void> {
  const response = await fetch(`/api/v1/rutas/hoja/pdf?placa=${encodeURIComponent(plate)}&fecha=${day}`, withAuth());
  if (!response.ok) {
    const body = await response.json() as { detail?: string };
    throw new ApiError(body.detail ?? "No se pudo descargar la hoja de ruta.", response.status);
  }
  const url = URL.createObjectURL(await response.blob());
  const link = document.createElement("a"); link.href = url; link.download = "hoja-ruta.pdf"; link.click(); URL.revokeObjectURL(url);
}

export function login(correo: string, clave: string): Promise<LoginResult> {
  return request<LoginResult>("/api/v1/auth/ingresar", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ correo, clave }),
  });
}

export function fetchPublicConfiguration(): Promise<{ cuentas_demo: boolean }> {
  return request("/api/v1/sistema/configuracion");
}

export type AuditEvent = {
  id: number;
  correo: string;
  accion: string;
  detalle: string | null;
  creado_en: string;
};

export function fetchAuditLog(limit?: number, beforeId?: number): Promise<AuditEvent[]> {
  if (limit === undefined && beforeId === undefined) {
    return request<AuditEvent[]>("/api/v1/auth/bitacora");
  }
  const query = new URLSearchParams();
  if (limit !== undefined) query.set("limite", String(limit));
  if (beforeId !== undefined) query.set("antes_de", String(beforeId));
  return request<AuditEvent[]>(`/api/v1/auth/bitacora?${query.toString()}`);
}

export async function downloadSustainabilityPdf(start?: string, end?: string, format: 'pdf' | 'csv' = 'pdf'): Promise<void> {
  const query = new URLSearchParams();
  if (start) query.set('fecha_inicio', start);
  if (end) query.set('fecha_fin', end);
  const suffix = query.size ? `?${query}` : '';
  const response = await fetch(`/api/v1/reportes/sostenibilidad/${format}${suffix}`, withAuth());
  if (response.status === 401 && loadSession()) {
    clearSession(true);
    window.location.assign("/ingresar");
  }
  if (!response.ok) {
    let detail = "No se pudo descargar el informe.";
    try {
      const body = (await response.json()) as { detail?: unknown };
      if (typeof body.detail === "string") {
        detail = body.detail;
      }
    } catch {
      detail = "No se pudo descargar el informe.";
    }
    throw new ApiError(detail, response.status);
  }
  const blob = await response.blob();
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = fileName(response.headers.get("Content-Disposition")) ?? `sostenibilidad.${format}`;
  link.click();
  URL.revokeObjectURL(url);
}

function fileName(disposition: string | null): string | null {
  const match = disposition?.match(/filename="([^"]+)"/);
  return match?.[1] ?? null;
}
