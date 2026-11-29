import { useEffect, useState } from "react";
import { assignDriver, downloadRouteSheet, fetchDrivers, type DriverAccount } from "../api";
import type { Vehicle } from "../types";

export function DriverAssignments({ vehicles }: { vehicles: Vehicle[] }) {
  const [drivers, setDrivers] = useState<DriverAccount[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [notice, setNotice] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [day, setDay] = useState(() => new Intl.DateTimeFormat("en-CA", { timeZone: "America/Lima" }).format(new Date()));
  useEffect(() => { fetchDrivers().then(setDrivers).catch(() => setError("No se pudieron consultar los conductores.")); }, []);
  async function assign(id: number, vehicleId: number | null) {
    setBusy(true); setError(null); setNotice(null);
    try {
      const saved = await assignDriver(id, vehicleId);
      setDrivers((items) => items.map((item) => item.id === id ? saved : item));
      setNotice("Asignación de conductor guardada.");
    } catch (reason) { setError(reason instanceof Error ? reason.message : "No se pudo asignar el conductor."); }
    finally { setBusy(false); }
  }
  return <section className="space-y-3 rounded-2xl bg-white p-4 ring-1 ring-stone-200">
    <h2 className="font-semibold">Conductores y hojas de ruta</h2>
    <label className="block text-sm">Jornada de la hoja de ruta<input className="ml-2 rounded border p-2" type="date" value={day} onChange={(event) => setDay(event.target.value)} /></label>
    {error ? <p role="alert" className="text-sm text-rose-800">{error}</p> : null}
    {notice ? <p role="status" className="text-sm text-emerald-900">{notice}</p> : null}
    {drivers.map((driver) => <div key={driver.id} className="flex flex-wrap items-center gap-2 border-t py-2">
      <label className="text-sm">{driver.nombre}<select aria-label={`Vehículo de ${driver.nombre}`} className="ml-2 rounded border p-2" disabled={busy} value={driver.vehiculo_id ?? ""} onChange={(event) => void assign(driver.id, event.target.value ? Number(event.target.value) : null)}>
        <option value="">Sin asignar</option>{vehicles.filter((vehicle) => vehicle.activo).map((vehicle) => <option key={vehicle.id} value={vehicle.id}>{vehicle.placa}</option>)}
      </select></label>
      {driver.vehiculo_id ? <button type="button" className="rounded border px-3 text-sm" onClick={() => {
        const vehicle = vehicles.find((item) => item.id === driver.vehiculo_id);
        if (vehicle) void downloadRouteSheet(vehicle.placa, day).catch((reason: unknown) => setError(reason instanceof Error ? reason.message : "No se pudo descargar la hoja."));
      }}>Hoja de ruta PDF</button> : null}
    </div>)}
    {drivers.length === 0 ? <p className="text-sm text-stone-600">No hay conductores activos disponibles.</p> : null}
  </section>;
}
