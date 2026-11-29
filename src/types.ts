export type GeoPoint = {
  type: "Point";
  coordinates: [number, number];
};

export type Order = {
  volumen_m3?: number | null;
  precision_ubicacion?: string;
  id: number;
  codigo_pedido: string;
  token_seguimiento?: string | null;
  vehiculo_asignado_id?: number | null;
  cliente_nombre: string;
  direccion_referencia: string;
  ubicacion: GeoPoint | null;
  altitud_msnm: number | null;
  peso_kg: number;
  ventana_inicio: string;
  ventana_fin: string;
  estado: string;
  estado_ubicacion: "geocodificado" | "pendiente_validacion";
};

export type Vehicle = {
  id: number;
  deposito_id: number;
  placa: string;
  modelo: string;
  capacidad_kg: number;
  capacidad_m3: number;
  tipo_combustible: string;
  rendimiento_km_gal: number;
  rendimiento_km_m3?: number | null;
  emision_base_co2_g_km: number;
  factor_penalizacion_pendiente: number;
  estado_operativo: "activo" | "mantenimiento" | "inactivo";
  activo: boolean;
};

export type Depot = {
  id: number;
  nombre: string;
  direccion: string;
  ubicacion: GeoPoint;
  altitud_msnm: number;
};

export type FeatureProperties = {
  sequence?: number;
  stop_type?: string;
  plate?: string;
  order_code?: string | null;
  customer?: string | null;
  address?: string | null;
  weight_kg?: number | null;
  volume_m3?: number | null;
  delivery_status?: string | null;
  window_start?: string | null;
  window_end?: string | null;
  title?: string;
  co2_g?: number;
  eta?: string | null;
  eta_estado?: string | null;
  wait_minutes?: number;
  late_minutes?: number;
  delivery_index?: number | null;
  distance_model?: string;
  distance_note?: string;
  kind?: string;
  geometry_kind?: string;
  road_part?: number;
};

export type RouteFeature = {
  type: "Feature";
  geometry:
    | { type: "Point"; coordinates: [number, number] }
    | { type: "LineString"; coordinates: [number, number][] };
  properties: FeatureProperties;
};

export type RouteMetadata = {
  advertencias?: string[];
  id: number;
  codigo: string;
  fecha_operacion: string;
  distancia_total_km: number;
  duracion_total_min: number;
  co2_estimado_kg: number;
  co2_referencia_kg: number;
  co2_evitado_kg: number;
  arboles_quinual_eq: number;
  quinual_kg_co2_por_ano: number;
  fitness: number;
  estado: string;
  feasible: boolean;
  pedidos: number;
  vehiculos_usados: number;
  restriccion_placa_aplicada?: boolean;
  exclusiones_placa?: { placa: string; ultimo_digito: number | null; motivo: string }[];
  linea_base_secuencial_km?: number | null;
  linea_base_secuencial_co2_kg?: number | null;
  ahorro_distancia_pct_vs_secuencial?: number | null;
  ahorro_co2_pct_vs_secuencial?: number | null;
  rn008_meta_distancia_cumplida?: boolean | null;
  rn008_meta_co2_cumplida?: boolean | null;
  pedidos_sin_asignar?: string[];
  nota_distancia?: string;
  geometria_vial_disponible?: boolean;
};

export type RouteOptimization = {
  type: "FeatureCollection";
  features: RouteFeature[];
  metadata: RouteMetadata;
};

export type OperationalIndicators = {
  consumo_estimado_m3?: number | null;
  consumo_estimado_kwh?: number | null; costo_estimado_pen?: number | null; base_metricas?: string;
  referencia_comparable?: boolean;
  fecha_inicio: string; fecha_fin: string; rutas: number; distancia_total_km: number; duracion_total_min: number;
  consumo_estimado_gal: number | null; co2_estimado_kg: number; co2_evitado_kg: number;
  arboles_quinual_eq: number | null; quinual_kg_co2_por_ano: number | null;
  linea_base_secuencial_km: number | null; linea_base_secuencial_co2_kg: number | null;
  ahorro_distancia_pct_vs_secuencial: number | null; ahorro_co2_pct_vs_secuencial: number | null;
};

export type DriverStop = {
  estado?: string | null;
  volumen_m3?: number | null;
  secuencia: number;
  tipo_parada: "depot_start" | "delivery" | "depot_end" | string;
  vehiculo_id: number;
  placa: string;
  codigo_pedido: string | null;
  cliente_nombre: string | null;
  direccion_referencia: string | null;
  peso_kg: number | null;
  ventana_inicio: string | null;
  ventana_fin: string | null;
  lat: number;
  lon: number;
  eta: string | null;
  co2_tramo_g: number;
};

export type ActiveRoute = {
  codigo: string;
  fecha_operacion: string;
  paradas: DriverStop[];
};

export type PublicOrderTracking = {
  estado: string;
  zona_entrega: string;
  lat_aprox: number;
  lon_aprox: number;
  ventana_inicio: string;
  ventana_fin: string;
  eta: string | null;
  paradas_previas: number;
  co2_evitado_kg: number;
};

export type OrderTracking = {
  codigo_pedido: string;
  cliente_nombre: string;
  direccion_referencia: string;
  estado: string;
  lat: number;
  lon: number;
  ventana_inicio: string;
  ventana_fin: string;
  eta: string | null;
  paradas_previas: number;
  distancia_km: number;
  co2_tramo_g: number;
  co2_evitado_kg: number;
  placa: string | null;
  codigo_ruta: string | null;
};

export const HUANCAYO_CENTER: [number, number] = [-12.06513, -75.20486];

export const ROUTE_COLORS = ["#0f766e", "#9a3412", "#1d4ed8", "#a16207", "#6d28d9", "#be123c"];
