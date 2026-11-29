import L from "leaflet";
import { Children, isValidElement, useEffect, useMemo, useState, type ReactElement, type ReactNode } from "react";
import { MapContainer, Marker, Polyline, Popup, TileLayer, useMap, useMapEvents, type MarkerProps } from "react-leaflet";
import { formatCo2, formatWindow, windowColor } from "../lib/format";
import { ordersOutsideRoute } from "../lib/routePresentation";
import { HUANCAYO_CENTER, ROUTE_COLORS, type Depot, type Order, type RouteFeature, type RouteOptimization, type Vehicle } from "../types";

type MapProps = {
  depot: Depot | null;
  orders: Order[];
  solution: RouteOptimization | null;
  vehicles?: Vehicle[];
  selectedPlate: string | null;
  onSelectPlate: (plate: string) => void;
  onSelectStop: (key: string) => void;
  onMapFailure: () => void;
};

type LatLng = [number, number];

function pinIcon(color: string, warehouse: boolean, label = ""): L.DivIcon {
  const mark = warehouse
    ? `<svg width="28" height="28" viewBox="0 0 28 28" aria-hidden="true">
        <path d="M14 2 3 9v15h7v-7h8v7h7V9Z" fill="#14532d" stroke="#fff" stroke-width="1.5"/>
      </svg>`
    : `<span style="display:flex;align-items:center;justify-content:center;width:22px;height:22px;border-radius:999px;background:${color};color:#fff;font:700 11px Segoe UI,sans-serif;border:2px solid #fff;box-shadow:0 1px 4px rgba(28,25,23,.45)">${label}</span>`;
  return L.divIcon({
    className: "eco-pin",
    html: `<div style="display:flex;width:48px;height:48px;align-items:center;justify-content:center">${mark}</div>`,
    iconSize: [48, 48],
    iconAnchor: [24, 24],
    popupAnchor: [0, warehouse ? -24 : -14],
  });
}

function ClusterMarkers({ children }: { children: ReactNode }) {
  const map = useMap();
  const [, refresh] = useState(0);
  useMapEvents({ zoomend: () => refresh((value) => value + 1), moveend: () => refresh((value) => value + 1) });
  const markers = Children.toArray(children).filter((child): child is ReactElement<MarkerProps> => isValidElement<MarkerProps>(child));
  if (typeof map.latLngToContainerPoint !== "function") return <>{children}</>;
  const groups: ReactElement<MarkerProps>[][] = [];
  for (const marker of markers) {
    const point = map.latLngToContainerPoint(marker.props.position);
    const group = groups.find((items) => point.distanceTo(map.latLngToContainerPoint(items[0]!.props.position)) < 72);
    if (group) group.push(marker); else groups.push([marker]);
  }
  return <>{groups.map((group) => group.length === 1 ? group[0] : <Marker key={group.map((item) => item.key).join("|")}
    position={group[0]!.props.position} icon={pinIcon("#14532d", false, String(group.length))}
    title={`${group.length} puntos cercanos: abrir lista`} alt={`${group.length} puntos cercanos: abrir lista`} keyboard>
    <Popup><div className="max-h-72 overflow-auto" tabIndex={0} role="region" aria-label="Puntos cercanos">
      <p className="font-semibold">Puntos cercanos</p>
      {group.map((item) => <div key={item.key} className="border-t py-2">
        {item.props.eventHandlers?.click ? <button type="button" className="min-h-12 w-full text-left font-semibold underline"
          onClick={() => item.props.eventHandlers?.click?.({} as L.LeafletMouseEvent)}>{item.props.title}</button>
          : <p className="font-semibold">{item.props.title}</p>}
        {isValidElement<{ children: ReactNode }>(item.props.children) ? item.props.children.props.children : null}
      </div>)}
    </div></Popup>
  </Marker>)}</>;
}

function toLatLng(coordinates: [number, number]): LatLng {
  return [coordinates[1], coordinates[0]];
}

function colorForPlate(plate: string, plates: string[]): string {
  const index = Math.max(0, plates.indexOf(plate));
  return ROUTE_COLORS[index % ROUTE_COLORS.length] ?? ROUTE_COLORS[0];
}

function FitTo({ boundsKey, positions }: { boundsKey: string; positions: LatLng[] }) {
  const map = useMap();
  useEffect(() => {
    if (positions.length === 0) {
      map.setView(HUANCAYO_CENTER, 13);
      return;
    }
    if (positions.length === 1) {
      map.setView(positions[0], 14);
      return;
    }
    map.fitBounds(positions, { padding: [40, 40], maxZoom: 14 });
  }, [boundsKey, map, positions]);
  return null;
}

function pointFeatures(solution: RouteOptimization | null): RouteFeature[] {
  if (!solution) {
    return [];
  }
  return solution.features.filter((feature) => feature.geometry.type === "Point");
}

function lineFeatures(solution: RouteOptimization | null): RouteFeature[] {
  if (!solution) {
    return [];
  }
  return solution.features.filter(
    (feature) =>
      feature.geometry.type === "LineString"
      && feature.properties.geometry_kind === "road"
      && feature.geometry.coordinates.length >= 2,
  );
}

export function MapView({ depot, orders, solution, vehicles, selectedPlate, onSelectPlate, onSelectStop, onMapFailure }: MapProps) {
  const roadLines = lineFeatures(solution);
  const lines = roadLines.filter((feature) => !selectedPlate || feature.properties.plate === selectedPlate);
  const points = useMemo(() => pointFeatures(solution).filter((feature) => !selectedPlate || feature.properties.plate === selectedPlate), [solution, selectedPlate]);
  const pendingOrders = useMemo(() => ordersOutsideRoute(orders, solution).filter((order) =>
    !selectedPlate || order.vehiculo_asignado_id == null || vehicles?.some((vehicle) => vehicle.placa === selectedPlate && vehicle.id === order.vehiculo_asignado_id)),
  [orders, solution, selectedPlate, vehicles]);
  const plates = useMemo(() => {
    const found = new Set<string>();
    for (const feature of solution?.features ?? []) {
      if (feature.properties.plate) {
        found.add(feature.properties.plate);
      }
    }
    return [...found].sort((left, right) => left.localeCompare(right));
  }, [solution]);

  const positions = useMemo(() => {
    const next: LatLng[] = [];
    if (depot) {
      next.push(toLatLng(depot.ubicacion.coordinates));
    }
    if (solution) {
      for (const feature of points) {
        if (feature.geometry.type === "Point") {
          next.push(toLatLng(feature.geometry.coordinates));
        }
      }
    }
    for (const order of pendingOrders) {
      if (order.ubicacion) {
        next.push(toLatLng(order.ubicacion.coordinates));
      }
    }
    return next;
  }, [depot, pendingOrders, points, solution]);

  const boundsKey = positions.map((pair) => pair.join(",")).join("|");

  return (
    <div className="relative h-full min-h-[420px] w-full">
      <MapContainer center={HUANCAYO_CENTER} zoom={13} className="h-full w-full" scrollWheelZoom keyboard aria-label="Mapa de rutas y paradas">
        <TileLayer
          attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
          eventHandlers={{ tileerror: onMapFailure }}
        />
        <FitTo boundsKey={boundsKey} positions={positions} />
        <ClusterMarkers>
        {depot ? (
          <Marker position={toLatLng(depot.ubicacion.coordinates)} icon={pinIcon("#14532d", true)} title={`Depósito ${depot.nombre}`} alt={`Depósito ${depot.nombre}`} keyboard>
            <Popup>
              <div className="text-sm text-stone-800">
                <p className="font-semibold">{depot.nombre}</p>
                <p>{depot.direccion}</p>
                <p className="text-stone-500">{Math.round(depot.altitud_msnm)} m s. n. m.</p>
              </div>
            </Popup>
          </Marker>
        ) : null}
        {points.map((feature) => {
              if (feature.geometry.type !== "Point" || feature.properties.stop_type !== "delivery") {
                return null;
              }
              const plate = feature.properties.plate ?? "";
              const [lon, lat] = feature.geometry.coordinates;
              return (
                <Marker
                  key={`${plate}-${feature.properties.sequence}-${feature.properties.order_code}`}
                  position={[lat, lon]}
                  icon={pinIcon(
                    windowColor(feature.properties.window_start),
                    false,
                    feature.properties.sequence ? String(feature.properties.sequence) : "",
                  )}
                  eventHandlers={{ click: () => { onSelectPlate(plate); onSelectStop(`${plate}:${feature.properties.sequence ?? 0}:${feature.properties.order_code ?? feature.properties.stop_type ?? "stop"}`); } }}
                  title={`Parada ${feature.properties.sequence ?? ""}: ${feature.properties.customer ?? "Cliente"}`}
                  alt={`Parada ${feature.properties.sequence ?? ""}: ${feature.properties.customer ?? "Cliente"}`}
                  keyboard
                >
                  <Popup>
                    <DeliveryPopup
                      customer={feature.properties.customer ?? "Cliente"}
                      address={feature.properties.title ?? "Sin referencia"}
                      windowLabel={formatWindow(feature.properties.window_start, feature.properties.window_end)}
                      co2={formatCo2(feature.properties.co2_g ?? null)}
                      plate={plate}
                    />
                  </Popup>
                </Marker>
              );
            })}
        {pendingOrders.map((order) => {
              if (!order.ubicacion) {
                return null;
              }
              const [lon, lat] = order.ubicacion.coordinates;
              return (
                <Marker
                  key={order.id}
                  position={[lat, lon]}
                  icon={pinIcon(windowColor(order.ventana_inicio), false, "+")}
                  title={`Pedido de ${order.cliente_nombre}`}
                  alt={`Pedido de ${order.cliente_nombre}`}
                  keyboard
                >
                  <Popup>
                    <DeliveryPopup
                      customer={order.cliente_nombre}
                      address={order.direccion_referencia}
                      windowLabel={formatWindow(order.ventana_inicio, order.ventana_fin)}
                      co2={formatCo2(null)}
                      plate={null}
                    />
                    <p className="mt-2 text-sm font-semibold text-amber-900">Pendiente de asignar a una ruta</p>
                  </Popup>
                </Marker>
              );
            })}
        </ClusterMarkers>
        {lines.map((feature) => {
          if (feature.geometry.type !== "LineString") {
            return null;
          }
          const plate = feature.properties.plate ?? "ruta";
          const positionsForLine = feature.geometry.coordinates.map(toLatLng);
          return (
            <Polyline
              key={`${plate}-${positionsForLine.map((pair) => pair.join(":")).join("|")}`}
              positions={positionsForLine}
              pathOptions={{ color: colorForPlate(plate, plates), weight: 5, opacity: 0.9 }}
            />
          );
        })}
      </MapContainer>
      <Legend
        plates={plates}
        selectedPlate={selectedPlate}
        onSelectPlate={onSelectPlate}
        showRoadWarning={plates.length > 0 && roadLines.length === 0}
      />
    </div>
  );
}

function DeliveryPopup({
  customer,
  address,
  windowLabel,
  co2,
  plate,
}: {
  customer: string;
  address: string;
  windowLabel: string;
  co2: string;
  plate: string | null;
}) {
  return (
    <div className="min-w-44 space-y-1 text-sm text-stone-800">
      <p className="font-semibold">{customer}</p>
      <p>{address}</p>
      <p>Ventana: {windowLabel}</p>
      <p>CO2 estimado: {co2}</p>
      {plate ? <p className="text-stone-500">Vehículo {plate}</p> : null}
    </div>
  );
}

function Legend({
  plates,
  selectedPlate,
  onSelectPlate,
  showRoadWarning,
}: {
  plates: string[];
  selectedPlate: string | null;
  onSelectPlate: (plate: string) => void;
  showRoadWarning: boolean;
}) {
  return (
    <div className="pointer-events-none absolute bottom-3 left-3 z-[500] max-w-[14rem] rounded-2xl bg-white/95 px-3 py-2 text-xs text-stone-700 shadow-lg ring-1 ring-stone-200">
      <p className="mb-1 font-semibold text-stone-900">Cómo leer el mapa</p>
      <ul className="space-y-1">
        <li>+ Pedido pendiente de ruta</li>
        <li className="flex items-center gap-2">
          <Dot color="#c2410c" /> Antes de las 9:00
        </li>
        <li className="flex items-center gap-2">
          <Dot color="#d97706" /> De 9:00 a 12:00
        </li>
        <li className="flex items-center gap-2">
          <Dot color="#4d7c0f" /> Después de las 12:00
        </li>
      </ul>
      {plates.length > 0 ? (
        <p className="mt-2 text-stone-500">El número dentro del punto es el orden de la parada.</p>
      ) : null}
      {showRoadWarning ? (
        <p className="mt-2 text-amber-800">Sin trazado vial en el mapa (OSRM no disponible o sin geometría).</p>
      ) : null}
      {plates.length > 0 ? (
        <ul className="mt-2 space-y-1 border-t border-stone-200 pt-2">
          {plates.map((plate) => (
            <li key={plate} className="flex items-center gap-2">
              <button type="button" className={`pointer-events-auto flex items-center gap-2 rounded px-1 ${selectedPlate === plate ? "bg-emerald-100 font-semibold" : ""}`} onClick={() => onSelectPlate(plate)}>
                <span className="inline-block h-1.5 w-5 rounded" style={{ background: colorForPlate(plate, plates) }} />{plate}
              </button>
            </li>
          ))}
        </ul>
      ) : null}
    </div>
  );
}

function Dot({ color }: { color: string }) {
  return <span className="inline-block h-2.5 w-2.5 rounded-full" style={{ background: color }} />;
}
import "leaflet/dist/leaflet.css";
