// @vitest-environment jsdom
import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, beforeEach, expect, it, vi } from "vitest";
import { DriverAssignments } from "./DriverAssignments";
import { BreakdownForm } from "./BreakdownForm";
import type { Vehicle } from "../types";

const api = vi.hoisted(() => ({ fetchDrivers: vi.fn(), assignDriver: vi.fn(), downloadRouteSheet: vi.fn(), reportBreakdown: vi.fn() }));
vi.mock("../api", () => api);
const vehicle = { id: 1, placa: "QA1-101", activo: true } as Vehicle;
const driver = { id: 7, nombre: "Conductor de prueba", vehiculo_id: null };
afterEach(cleanup);
beforeEach(() => { vi.clearAllMocks(); api.fetchDrivers.mockResolvedValue([driver]); });

it("asigna un conductor y descarga su hoja de ruta", async () => {
  api.assignDriver.mockResolvedValue({ ...driver, vehiculo_id: 1 });
  api.downloadRouteSheet.mockResolvedValue(undefined);
  render(<DriverAssignments vehicles={[vehicle]} />);
  fireEvent.change(await screen.findByRole("combobox"), { target: { value: "1" } });
  await screen.findByText("Asignación de conductor guardada.");
  fireEvent.click(screen.getByRole("button", { name: "Hoja de ruta PDF" }));
  await waitFor(() => expect(api.downloadRouteSheet).toHaveBeenCalledWith(vehicle.placa, expect.stringMatching(/^\d{4}-\d{2}-\d{2}$/)));
});

it("conserva la selección previa cuando hay conflicto de asignación", async () => {
  api.assignDriver.mockRejectedValue(new Error("La unidad ya tiene conductor."));
  render(<DriverAssignments vehicles={[vehicle]} />);
  fireEvent.change(await screen.findByRole("combobox"), { target: { value: "1" } });
  expect(await screen.findByRole("alert")).toHaveProperty("textContent", "La unidad ya tiene conductor.");
  expect((screen.getByRole("combobox") as HTMLSelectElement).value).toBe("");
});

it("registra avería y actualiza el plan visible", async () => {
  api.reportBreakdown.mockResolvedValue({ mensaje: "Pendientes redistribuidos." }); const saved = vi.fn();
  render(<BreakdownForm vehicles={[vehicle]} day="2026-11-28" onSaved={saved} />);
  fireEvent.click(screen.getByText("Registrar avería y redistribuir pendientes"));
  fireEvent.change(screen.getByLabelText("Vehículo averiado"), { target: { value: "1" } });
  fireEvent.change(screen.getByLabelText("Motivo de avería"), { target: { value: "Fallo de motor" } });
  fireEvent.submit(screen.getByRole("button", { name: "Registrar y reoptimizar" }).closest("form")!);
  await screen.findByText("Pendientes redistribuidos."); expect(saved).toHaveBeenCalledOnce();
});

it("muestra imposibilidad sin declarar una redistribución exitosa", async () => {
  api.reportBreakdown.mockRejectedValue(new Error("No hay capacidad restante."));
  render(<BreakdownForm vehicles={[vehicle]} day="2026-11-28" onSaved={vi.fn()} />);
  fireEvent.click(screen.getByText("Registrar avería y redistribuir pendientes"));
  fireEvent.submit(screen.getByRole("button", { name: "Registrar y reoptimizar" }).closest("form")!);
  expect(await screen.findByRole("alert")).toHaveProperty("textContent", "No hay capacidad restante.");
});
