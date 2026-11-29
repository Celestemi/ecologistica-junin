import { test, expect, type Page, type APIRequestContext } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";
import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";

const python = process.env.E2E_PYTHON || (process.platform === "win32" ? ".venv/Scripts/python.exe" : ".venv/bin/python");
const day = new Intl.DateTimeFormat("en-CA", { timeZone: "America/Lima" }).format(new Date());
const passwords: Record<string, string> = { admin: "Admin.2026", operador: "Operador.2026", conductor: "Conductor.2026", auditor: "Auditor.2026", gerente: "Gerente.2026" };

test.beforeEach(() => {
  execFileSync(python, ["-m", "scripts.e2e_database"], { env: { ...process.env,
    DATABASE_URL: process.env.E2E_DATABASE_URL || "postgresql+asyncpg://ecologistica:local-verificacion@127.0.0.1:25436/ecologistica_e2e",
    ECOLOGISTICA_TEST_DISPOSABLE: "1", APP_ENVIRONMENT: "demo", ALLOW_DEMO_ACCOUNTS: "true", AUTH_BCRYPT_ROUNDS: "4", OSRM_BASE_URL: "" }, stdio: "pipe" });
});

async function login(page: Page, role = "operador") {
  await page.goto("/ingresar");
  const email = page.getByLabel("Correo", { exact: true });
  await email.pressSequentially(`${role}@distrirapido.pe`, { delay: 5 });
  await expect(email).toHaveValue(`${role}@distrirapido.pe`);
  await page.getByLabel("Contraseña", { exact: true }).fill(passwords[role]!);
  await expect(email).toHaveValue(`${role}@distrirapido.pe`);
  await page.getByRole("button", { name: "Ingresar", exact: true }).click();
  await expect(page).not.toHaveURL(/ingresar/);
}

async function headers(request: APIRequestContext, role = "operador") {
  const response = await request.post("/api/v1/auth/ingresar", { data: { correo: `${role}@distrirapido.pe`, clave: passwords[role] } });
  expect(response.ok()).toBeTruthy();
  return { Authorization: `Bearer ${(await response.json()).access_token}` };
}

async function createOrders(request: APIRequestContext, count = 3, weight = 10) {
  const auth = await headers(request);
  const codes = Array.from({ length: count }, (_, i) => `DEMO-${i + 1}`);
  const response = await request.post(`/api/v1/jornadas/${day}/importar`, { headers: auth, data: { csv:
    "codigo,cliente,direccion,peso_kg,volumen_m3,hora_inicio,hora_fin,lat,lon,altitud\n" +
    codes.map((code, i) => `${code},Cliente demostración ${i + 1},Av. Ferrocarril El Tambo,${weight},0.1,00:00,23:59,${-12.052 - i * .0001},-75.212,3250`).join("\n") } });
  expect(response.ok()).toBeTruthy(); expect((await response.json()).aceptados).toBe(count);
  return { auth, codes };
}

async function plan(request: APIRequestContext) {
  const { auth, codes } = await createOrders(request);
  // La demo necesita pedidos en el vehículo vinculado al conductor.
  const fleet = await (await request.get("/api/v1/flota", { headers: auth })).json();
  const vehicle = fleet.find((v: { placa: string }) => v.placa === "W4U-158");
  const orders = await (await request.get(`/api/v1/jornadas/${day}`, { headers: auth })).json();
  for (const order of orders.pedidos) {
    const assigned = await request.patch(`/api/v1/pedidos/${order.id}/vehiculo`, { headers: auth, data: { vehiculo_asignado_id: vehicle.id } });
    expect(assigned.ok()).toBeTruthy();
  }
  const response = await request.post(`/api/v1/optimizar-rutas?fecha=${day}`, { headers: auth });
  expect(response.status()).toBe(201);
  return { auth, codes, result: await response.json(), vehicle };
}

test("01 · inicio de sesión válido y sesión backend", async ({ page }) => {
  await login(page); await expect(page.getByRole("heading", { name: "Control de ruta" })).toBeVisible();
  const result = await page.evaluate(async () => {
    const session = JSON.parse(sessionStorage.getItem("eco-sesion")!);
    return (await fetch("/api/v1/auth/yo", { headers: { Authorization: `Bearer ${session.token}` } })).status;
  });
  expect(result).toBe(200);
});

test("02 · credenciales inválidas y bloqueo tras tres fallos", async ({ page, request }) => {
  await page.goto("/ingresar"); await page.getByLabel("Correo", { exact: true }).fill("operador@distrirapido.pe");
  await page.getByLabel("Contraseña", { exact: true }).fill("incorrecta.2026");
  await page.getByRole("button", { name: "Ingresar", exact: true }).click();
  await expect(page.getByRole("alert")).toContainText("incorrectos");
  for (let i = 0; i < 2; i++) expect((await request.post("/api/v1/auth/ingresar", { data: { correo: "operador@distrirapido.pe", clave: "incorrecta.2026" } })).status()).toBe(401);
  const blocked = await request.post("/api/v1/auth/ingresar", { data: { correo: "operador@distrirapido.pe", clave: passwords.operador } });
  expect(blocked.status()).toBe(401); expect((await blocked.json()).detail).toContain("bloqueada");
});

test("03 · auditor de solo lectura y conductor aislado", async ({ page, request }) => {
  await login(page, "auditor"); await expect(page.getByRole("button", { name: /Generar rutas/ })).toHaveCount(0);
  const audit = await headers(request, "auditor");
  expect((await request.post(`/api/v1/optimizar-rutas?fecha=${day}`, { headers: audit })).status()).toBe(403);
  const driver = await headers(request, "conductor");
  expect((await request.get("/api/v1/rutas/activas?placa=E7M-304", { headers: driver })).status()).toBe(403);
});

test("04 · registro y edición de vehículo persistentes", async ({ page }) => {
  await login(page, "admin"); await page.goto("/flota");
  const form = page.locator("form"); await form.getByLabel("Placa", { exact: true }).fill("QA1-101");
  await form.getByLabel("Modelo", { exact: true }).fill("Furgón de prueba");
  await form.getByRole("button", { name: "Guardar en la flota" }).click();
  await expect(page.getByRole("status")).toContainText("registrado");
  await page.locator("aside").getByLabel("Modelo", { exact: true }).fill("Furgón actualizado");
  await page.getByRole("button", { name: "Guardar cambios", exact: true }).click();
  await expect(page.getByRole("status")).toContainText("Cambios guardados");
  await page.reload(); await expect(page.getByText(/Furgón actualizado/).first()).toBeVisible();
});

test("05 · placa duplicada sin segunda alta", async ({ page }) => {
  await login(page, "admin"); await page.goto("/flota"); const form = page.locator("form");
  await form.getByLabel("Placa", { exact: true }).fill("W4U-158"); await form.getByLabel("Modelo", { exact: true }).fill("Duplicado");
  await form.getByRole("button", { name: "Guardar en la flota" }).click();
  await expect(page.getByRole("alert")).toContainText("Ya existe");
});

test("06 · importación CSV con aceptación y rechazo", async ({ page }) => {
  await login(page); await page.goto(`/pedidos?fecha=${day}`);
  await page.getByText("Importar varios pedidos desde archivo", { exact: true }).click();
  await page.locator("textarea").first().fill("codigo,cliente,direccion,peso_kg,hora_inicio,hora_fin,lat,lon,altitud\nCSV-001,Cliente CSV,El Tambo,12,08:00,23:59,-12.052,-75.212,3250\nCSV-002,Cliente inválido,El Tambo,-1,08:00,23:59,-12.052,-75.212,3250");
  await page.getByRole("button", { name: "Importar jornada", exact: true }).click();
  await expect(page.getByText("CSV-001", { exact: true }).first()).toBeVisible();
  await expect(page.getByRole("status")).toContainText("1 rechazados");
});

test("07 · importación Excel real", async ({ page }) => {
  execFileSync(python, ["-c", "from openpyxl import Workbook; from pathlib import Path; w=Workbook(); s=w.active; s.append(['codigo','cliente','direccion','peso_kg','hora_inicio','hora_fin','lat','lon','altitud']); s.append(['XLS-001','Cliente Excel','El Tambo',12,'08:00','23:59',-12.052,-75.212,3250]); Path('.runtime').mkdir(exist_ok=True); w.save('.runtime/import.xlsx')"]);
  await login(page); await page.goto(`/pedidos?fecha=${day}`); await page.getByText("Importar varios pedidos desde archivo", { exact: true }).click();
  await page.locator('input[type="file"]').setInputFiles(".runtime/import.xlsx");
  await expect(page.getByText("XLS-001", { exact: true }).first()).toBeVisible();
});

test("08 · validación de ubicación y ventanas inválidas", async ({ request }) => {
  const auth = await headers(request);
  const body = { codigo_pedido: "INVALIDO", cliente_nombre: "Prueba", direccion_referencia: "Fuera del valle", peso_kg: 10, lat: -12, lon: -77, altitud_msnm: 3250, ventana_inicio: `${day}T10:00:00-05:00`, ventana_fin: `${day}T09:00:00-05:00` };
  expect((await request.post("/api/v1/pedidos", { headers: auth, data: body })).status()).toBe(400);
  body.ventana_fin = `${day}T23:59:00-05:00`;
  expect((await request.post("/api/v1/pedidos", { headers: auth, data: body })).status()).toBe(400);
});

test("09 · generación desde la interfaz y persistencia", async ({ page, request }) => {
  await createOrders(request); await login(page); await page.getByLabel("Jornada de rutas").fill(day);
  await page.getByRole("button", { name: "Ejecutar Optimización Ecológica VRPTW", exact: true }).click();
  await expect(page.getByRole("status").filter({ hasText: "optimizadas" })).toBeVisible({ timeout: 45_000 });
  await page.reload(); await expect(page.getByRole("button", { name: "Vista tabular" })).toBeVisible();
});

test("10 · rechazo de carga superior a la flota", async ({ request }) => {
  const { auth } = await createOrders(request, 1, 5000);
  const response = await request.post(`/api/v1/optimizar-rutas?fecha=${day}`, { headers: auth });
  expect(response.status()).toBe(409);
  expect((await request.get(`/api/v1/rutas/mapa?fecha=${day}`, { headers: auth })).status()).toBe(404);
});

test("11 · ETA dentro de ventanas y asignación única", async ({ request }) => {
  const { result, codes } = await plan(request);
  const stops = result.features.filter((f: { properties: { stop_type: string } }) => f.properties.stop_type === "delivery");
  expect(new Set(stops.map((f: { properties: { order_code: string } }) => f.properties.order_code)).size).toBe(codes.length);
  for (const stop of stops) {
    expect(Date.parse(stop.properties.eta)).toBeGreaterThanOrEqual(Date.parse(`${day}T00:00:00-05:00`));
    expect(Date.parse(stop.properties.eta)).toBeLessThanOrEqual(Date.parse(`${day}T23:59:00-05:00`));
  }
});

test("12 · mapa, filtro y detalle tabular", async ({ page, request }) => {
  await plan(request); await login(page); await page.getByLabel("Jornada de rutas").fill(day);
  await expect(page.locator(".leaflet-container")).toBeVisible();
  await page.getByRole("button", { name: "Vista tabular" }).click();
  await expect(page.getByRole("table")).toBeVisible();
  await page.getByRole("button", { name: /Cliente demostración 1.*seleccionar parada/ }).click();
  await expect(page.getByText("Cliente demostración 1", { exact: false }).first()).toBeVisible();
});

test("13 · indicadores reales y filtros", async ({ page, request }) => {
  const { auth } = await plan(request); await login(page); await page.getByLabel("Jornada de rutas").fill(day);
  await expect(page.getByText("Emisiones estimadas", { exact: true })).toBeVisible();
  const indicators = await (await request.get(`/api/v1/indicadores?fecha_inicio=${day}&fecha_fin=${day}`, { headers: auth })).json();
  expect(indicators.distancia_total_km).toBeGreaterThan(0); expect(indicators.rutas).toBeGreaterThan(0);
  await page.getByLabel("Desde", { exact: true }).fill("2020-01-01"); await page.getByLabel("Hasta", { exact: true }).fill("2020-01-01");
  await expect(page.getByText("No hay información para el periodo seleccionado.")).toBeVisible();
});

test("14 · descarga PDF válida", async ({ page, request }) => {
  await plan(request); await login(page); const download = page.waitForEvent("download");
  await page.getByRole("button", { name: "Informe PDF", exact: true }).click();
  const artifact = await download; const path = await artifact.path();
  expect(readFileSync(path!).subarray(0, 5).toString()).toBe("%PDF-");
});

test("15 · descarga CSV y cabeceras", async ({ page, request }) => {
  const { codes } = await plan(request);
  const driver = await headers(request, "conductor");
  expect((await request.post(`/api/v1/pedidos/${codes[0]}/entrega`, { headers: driver, data: {
    operation_id: "csv-delivery-00001", delivered_at: new Date().toISOString(),
  } })).ok()).toBeTruthy();
  await login(page); const download = page.waitForEvent("download");
  await page.getByRole("button", { name: "Descargar CSV del periodo" }).click();
  const artifact = await download; expect(readFileSync((await artifact.path())!, "utf8")).toContain("version_plan");
});

test("16 · incidente y reoptimización por WebSocket real", async ({ page, request }) => {
  const { result } = await plan(request); await login(page, "conductor");
  await expect(page.getByText("Despacho en línea", { exact: true })).toBeVisible();
  await page.getByRole("button", { name: "Tráfico denso", exact: true }).click();
  await expect(page.getByText(/Ruta recalculada/)).toBeVisible({ timeout: 30_000 });
  const auth = await headers(request);
  const next = await (await request.get(`/api/v1/rutas/mapa?fecha=${day}`, { headers: auth })).json();
  expect(next.metadata.id).toBeGreaterThan(result.metadata.id);
});

test("17 · cancelación conserva un snapshot consistente", async ({ page, request }) => {
  await plan(request); await login(page, "conductor"); await expect(page.getByText("Despacho en línea", { exact: true })).toBeVisible();
  await page.getByRole("button", { name: "Cliente ausente", exact: true }).click();
  await expect(page.getByText(/Ruta recalculada/)).toBeVisible({ timeout: 30_000 });
});

async function delivery(page: Page) {
  await page.getByRole("button", { name: "Confirmar entrega", exact: true }).click();
  // Imagen PNG raster válida y pequeña, sin servicios de almacenamiento externos.
  const buffer = Buffer.from("iVBORw0KGgoAAAANSUhEUgAAAAIAAAACCAIAAAD91JpzAAAAE0lEQVR4nGP8//8/AwMDEwMYAAAkBgMBXaJOiAAAAABJRU5ErkJggg==", "base64");
  await page.getByLabel(/Foto del comprobante/).setInputFiles({ name: "conformidad.png", mimeType: "image/png", buffer });
  await page.getByRole("button", { name: "Registrar entrega", exact: true }).click();
}

test("18 · registro de entrega y comprobante persistentes", async ({ page, request }) => {
  await plan(request); await login(page, "conductor"); await delivery(page);
  await expect(page.getByText("Entregas pendientes sincronizadas.")).toBeVisible();
  await page.reload(); await expect(page.getByText("1 de 3 entregas", { exact: true })).toBeVisible();
});

test("19 · entrega offline, recarga y sincronización sin duplicados", async ({ page, context, request }) => {
  await plan(request); await login(page, "conductor");
  await page.evaluate(async () => { await navigator.serviceWorker.ready; });
  await expect(page.getByRole("button", { name: "Confirmar entrega", exact: true })).toBeVisible();
  await context.setOffline(true); await delivery(page);
  await expect(page.getByText("1 pendiente(s) de sincronización", { exact: true })).toBeVisible();
  await page.reload(); await expect(page.getByText("1 pendiente(s) de sincronización", { exact: true })).toBeVisible();
  await context.setOffline(false); await page.evaluate(() => window.dispatchEvent(new Event("online")));
  await expect(page.getByText("Entregas pendientes sincronizadas.")).toBeVisible();
  await page.reload(); await expect(page.getByText("1 de 3 entregas", { exact: true })).toBeVisible();
});

test("20 · fallo HTTP visible y recuperación de red", async ({ page, context }) => {
  await login(page);
  await expect(page.getByRole("button", { name: "Actualizar pedidos", exact: true })).toBeEnabled();
  await context.setOffline(true);
  await page.getByRole("button", { name: "Actualizar pedidos", exact: true }).click();
  await expect(page.getByRole("alert").first()).toBeVisible();
  await context.setOffline(false); await page.getByRole("button", { name: "Actualizar pedidos", exact: true }).click();
  await expect(page.getByRole("button", { name: "Actualizar pedidos", exact: true })).toBeEnabled();
});

test("21 · móvil, teclado y axe WCAG AA", async ({ page, request }, info) => {
  await plan(request); await page.setViewportSize({ width: 390, height: 844 }); await login(page, "conductor");
  await expect(page.getByRole("button", { name: "Confirmar entrega", exact: true })).toBeVisible();
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBeTruthy();
  const results = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21aa", "wcag22aa"]).analyze();
  await info.attach("axe-conductor", { body: JSON.stringify(results, null, 2), contentType: "application/json" });
  expect(results.violations).toEqual([]);
  const bounds = await page.getByRole("button", { name: "Confirmar entrega", exact: true }).boundingBox();
  expect(bounds!.height).toBeGreaterThanOrEqual(48); expect(bounds!.width).toBeGreaterThanOrEqual(48);
  const trigger = page.getByRole("button", { name: "Confirmar entrega", exact: true });
  await trigger.click();
  const dialog = page.getByRole("dialog", { name: "Firma de entrega" });
  await expect(dialog).toBeFocused(); await page.keyboard.press("Tab");
  expect(await page.evaluate(() => Boolean(document.activeElement?.closest('[role="dialog"]')))).toBeTruthy();
  await page.keyboard.press("Escape"); await expect(dialog).toHaveCount(0); await expect(trigger).toBeFocused();
});

test("22 · cierre de sesión revoca acceso", async ({ page, request }) => {
  await login(page);
  const token = await page.evaluate(() => JSON.parse(sessionStorage.getItem("eco-sesion")!).token);
  await page.getByRole("button", { name: "Salir", exact: true }).click(); await expect(page).toHaveURL(/ingresar/);
  await expect.poll(async () => (await request.get("/api/v1/auth/yo", { headers: { Authorization: `Bearer ${token}` } })).status()).toBe(401);
});

test("23 · hoja de ruta, entrega, avería y nueva asignación", async ({ page, request }) => {
  await plan(request); await login(page, "conductor"); await delivery(page);
  await expect(page.getByText("Entregas pendientes sincronizadas.")).toBeVisible();
  await page.getByRole("button", { name: "Salir", exact: true }).click();
  await login(page); await page.getByLabel("Jornada de rutas").fill(day);
  await page.getByText("Registrar avería y redistribuir pendientes", { exact: true }).click();
  await page.getByLabel("Vehículo averiado").selectOption("1");
  await page.getByLabel("Motivo de avería").fill("Avería mecánica de demostración");
  await page.getByRole("button", { name: "Registrar y reoptimizar", exact: true }).click();
  await expect(page.getByText("Avería registrada y pedidos pendientes redistribuidos.", { exact: true })).toBeVisible({ timeout: 30_000 });
  await page.goto("/flota");
  await page.getByRole("combobox", { name: "Vehículo de Pedro Quispe" }).selectOption("2");
  await expect(page.getByText("Asignación de conductor guardada.")).toBeVisible();
  const download = page.waitForEvent("download"); await page.getByRole("button", { name: "Hoja de ruta PDF", exact: true }).click();
  expect(readFileSync((await (await download).path())!).subarray(0, 5).toString()).toBe("%PDF-");
});

test("24 · axe en ingreso, despacho, flota y pedidos", async ({ page, request }, info) => {
  await page.goto("/ingresar");
  for (const path of ["/ingresar", "/", "/flota", "/pedidos"]) {
    if (path === "/") { await plan(request); await login(page); }
    else await page.goto(path);
    await expect(page.getByRole("heading", { level: 1 })).toBeVisible();
    if (path !== "/ingresar") await expect(page.getByRole("button", { name: "Salir", exact: true })).toBeVisible();
    if (path === "/" || path === "/pedidos") await expect(page.locator(".leaflet-container")).toBeVisible();
    const result = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21aa", "wcag22aa"]).analyze();
    await info.attach(`axe-${path.replaceAll("/", "_")}`, { body: JSON.stringify(result, null, 2), contentType: "application/json" });
    expect(result.violations).toEqual([]);
  }
});

test("25 · navegación, API ordinaria y disponibilidad observada", async ({ page, request }, info) => {
  await page.addInitScript(() => {
    const target = window as unknown as { lcp?: number };
    if (PerformanceObserver.supportedEntryTypes.includes("largest-contentful-paint")) {
      new PerformanceObserver((list) => { target.lcp = list.getEntries().at(-1)?.startTime; }).observe({ type: "largest-contentful-paint", buffered: true });
    }
  });
  await login(page);
  await page.goto("/");
  await expect(page.getByRole("heading", { name: "Control de ruta" })).toBeVisible();
  if (await page.evaluate(() => PerformanceObserver.supportedEntryTypes.includes("largest-contentful-paint"))) {
    await expect.poll(() => page.evaluate(() => (window as unknown as { lcp?: number }).lcp ?? null)).not.toBeNull();
  }
  const vitals = await page.evaluate(() => {
    const navigation = performance.getEntriesByType("navigation")[0] as PerformanceNavigationTiming;
    return { ttfb_ms: navigation.responseStart - navigation.requestStart,
      fcp_ms: performance.getEntriesByName("first-contentful-paint")[0]?.startTime ?? null,
      lcp_ms: (window as unknown as { lcp?: number }).lcp ?? null,
      load_ms: navigation.loadEventEnd - navigation.startTime };
  });
  const samples = []; const start = new Date().toISOString();
  for (let i = 0; i < 10; i++) {
    const before = performance.now(); const response = await request.get("/health/db");
    samples.push({ status: response.status(), duration_ms: performance.now() - before });
  }
  const mean = samples.reduce((sum, sample) => sum + sample.duration_ms, 0) / samples.length;
  await info.attach("rendimiento-y-disponibilidad", { body: JSON.stringify({ scope: "Navegación local de despacho y diez sondas de salud PostGIS; sin extrapolación anual", browser: info.project.name,
    start, end: new Date().toISOString(), vitals, samples, api_mean_ms: mean, availability_pct: samples.filter((sample) => sample.status === 200).length * 10 }, null, 2), contentType: "application/json" });
  expect(samples.every((sample) => sample.status === 200)).toBeTruthy(); expect(mean).toBeLessThan(500);
});
