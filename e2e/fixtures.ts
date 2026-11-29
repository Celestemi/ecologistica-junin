import { expect, type Page, type APIRequestContext } from "@playwright/test";
import { execFileSync } from "node:child_process";

export const python = process.env.E2E_PYTHON || (process.platform === "win32" ? ".venv/Scripts/python.exe" : ".venv/bin/python");
export const day = new Intl.DateTimeFormat("en-CA", { timeZone: "America/Lima" }).format(new Date());
// Las incidencias usan una jornada futura para no depender del cierre de día del host.
export const incidentDay = new Intl.DateTimeFormat("en-CA", { timeZone: "America/Lima" }).format(new Date(Date.now()+86_400_000));
export const passwords: Record<string, string> = { admin: "Admin.2026", operador: "Operador.2026", conductor: "Conductor.2026", auditor: "Auditor.2026", gerente: "Gerente.2026" };

export function seed() {
  execFileSync(python, ["-m", "scripts.e2e_database"], { env: { ...process.env,
    DATABASE_URL: process.env.E2E_DATABASE_URL || "postgresql+asyncpg://ecologistica:local-verificacion@127.0.0.1:25436/ecologistica_e2e",
    ECOLOGISTICA_TEST_DISPOSABLE: "1", APP_ENVIRONMENT: "demo", ALLOW_DEMO_ACCOUNTS: "true", AUTH_BCRYPT_ROUNDS: "4", OSRM_BASE_URL: "" }, stdio: "pipe" });
}

export async function login(page: Page, role = "operador") {
  await page.goto("/ingresar");
  const email = page.getByLabel("Correo", { exact: true });
  await email.pressSequentially(`${role}@distrirapido.pe`, { delay: 5 });
  await expect(email).toHaveValue(`${role}@distrirapido.pe`);
  await page.getByLabel("Contraseña", { exact: true }).fill(passwords[role]!);
  await expect(email).toHaveValue(`${role}@distrirapido.pe`);
  await page.getByRole("button", { name: "Ingresar", exact: true }).click();
  await expect(page).not.toHaveURL(/ingresar/);
  await expect(page.getByRole("button",{name:"Salir",exact:true})).toBeVisible();
}

export async function headers(request: APIRequestContext, role = "operador") {
  const response = await request.post("/api/v1/auth/ingresar", { data: { correo: `${role}@distrirapido.pe`, clave: passwords[role] } });
  expect(response.ok()).toBeTruthy();
  return { Authorization: `Bearer ${(await response.json()).access_token}` };
}

export async function createOrders(request: APIRequestContext, count = 3, weight = 10, operationDay = day) {
  const auth = await headers(request);
  const codes = Array.from({ length: count }, (_, i) => `DEMO-${i + 1}`);
  const response = await request.post(`/api/v1/jornadas/${operationDay}/importar`, { headers: auth, data: { csv:
    "codigo,cliente,direccion,peso_kg,volumen_m3,hora_inicio,hora_fin,lat,lon,altitud\n" +
    codes.map((code, i) => `${code},Cliente demostración ${i + 1},Av. Ferrocarril El Tambo,${weight},0.1,00:00,23:59,${-12.052 - i * .0001},-75.212,3250`).join("\n") } });
  expect(response.ok()).toBeTruthy(); expect((await response.json()).aceptados).toBe(count);
  return { auth, codes };
}

export async function plan(request: APIRequestContext, operationDay = day) {
  const { auth, codes } = await createOrders(request,3,10,operationDay);
  // La demo necesita pedidos en el vehículo vinculado al conductor.
  const fleet = await (await request.get("/api/v1/flota", { headers: auth })).json();
  const vehicle = fleet.find((v: { placa: string }) => v.placa === "W4U-158");
  const orders = await (await request.get(`/api/v1/jornadas/${operationDay}`, { headers: auth })).json();
  for (const order of orders.pedidos) {
    const assigned = await request.patch(`/api/v1/pedidos/${order.id}/vehiculo`, { headers: auth, data: { vehiculo_asignado_id: vehicle.id } });
    expect(assigned.ok()).toBeTruthy();
  }
  const response = await request.post(`/api/v1/optimizar-rutas?fecha=${operationDay}`, { headers: auth });
  expect(response.status()).toBe(201);
  return { auth, codes, result: await response.json(), vehicle };
}

export async function delivery(page: Page) {
  await page.getByRole("button", { name: "Confirmar entrega", exact: true }).click();
  // Imagen PNG raster válida y pequeña, sin servicios de almacenamiento externos.
  const buffer = Buffer.from("iVBORw0KGgoAAAANSUhEUgAAAAIAAAACCAIAAAD91JpzAAAAE0lEQVR4nGP8//8/AwMDEwMYAAAkBgMBXaJOiAAAAABJRU5ErkJggg==", "base64");
  await page.getByLabel(/Foto del comprobante/).setInputFiles({ name: "conformidad.png", mimeType: "image/png", buffer });
  await page.getByRole("button", { name: "Registrar entrega", exact: true }).click();
}

