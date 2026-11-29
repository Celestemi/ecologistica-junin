import { execFileSync } from "node:child_process";

const database=process.env.E2E_DATABASE_URL;
if (!database) throw new Error("Define E2E_DATABASE_URL para la base descartable.");
const parsed=new URL(database.replace("postgresql+asyncpg:","postgresql:"));
if (parsed.pathname!=="/ecologistica_e2e" || !["127.0.0.1","localhost"].includes(parsed.hostname)) throw new Error("La semilla requiere ecologistica_e2e local y aislada.");
const base=process.env.AUDIT_BASE_URL ?? "http://127.0.0.1:18080";
if (!["127.0.0.1","localhost"].includes(new URL(base).hostname)) throw new Error("La API de pruebas debe ser local.");
const python=process.env.E2E_PYTHON ?? (process.platform==="win32" ? ".venv/Scripts/python.exe" : ".venv/bin/python");
let ready=false;
for (let attempt=0;attempt<50;attempt++) {
  try { ready=(await fetch(base+"/health/db",{signal:AbortSignal.timeout(2000)})).ok; } catch { ready=false; }
  if (ready) break;
  await new Promise(resolve=>setTimeout(resolve,200));
}
if (!ready) throw new Error("La API/PostGIS de pruebas no está disponible.");
execFileSync(python,["-m","scripts.e2e_database"],{stdio:"inherit",env:{...process.env,
  DATABASE_URL:database,ECOLOGISTICA_TEST_DISPOSABLE:"1",APP_ENVIRONMENT:"demo",ALLOW_DEMO_ACCOUNTS:"true",AUTH_BCRYPT_ROUNDS:"4",OSRM_BASE_URL:""}});
async function api(path,body,token,method) {
  const response=await fetch(base+path,{method:method ?? (body ? "POST" : "GET"),
    headers:{"Content-Type":"application/json",...(token ? {Authorization:`Bearer ${token}`} : {})},
    ...(body ? {body:JSON.stringify(body)} : {})});
  if (!response.ok) throw new Error(`${path}: HTTP ${response.status()} ${await response.text()}`);
  return response.json();
}
const session=await api("/api/v1/auth/ingresar",{correo:"operador@distrirapido.pe",clave:"Operador.2026"});
const token=session.access_token;
const day=new Intl.DateTimeFormat("en-CA",{timeZone:"America/Lima"}).format(new Date());
const points=[[-12.038,-75.216],[-12.06513,-75.20486],[-12.087,-75.205],[-12.039,-75.216],[-12.066,-75.20486],[-12.088,-75.205]];
const csv="codigo,cliente,direccion,peso_kg,volumen_m3,hora_inicio,hora_fin,lat,lon,altitud\n"+
  points.map(([lat,lon],i)=>`PERF-${i},Cliente de rendimiento ${i},Punto sintético en distrito,10,0.1,00:00,23:59,${lat},${lon},3270`).join("\n");
const report=await api(`/api/v1/jornadas/${day}/importar`,{csv},token);
if (report.aceptados!==6) throw new Error("El conjunto de prueba no se importó completamente.");
const fleet=await api("/api/v1/flota",null,token);
const vehicle=fleet.find(item=>item.placa==="W4U-158");
if (!vehicle) throw new Error("Falta el vehículo del conductor de prueba.");
const orders=await api(`/api/v1/jornadas/${day}`,null,token);
for (const order of orders.pedidos) await api(`/api/v1/pedidos/${order.id}/vehiculo`,{vehiculo_asignado_id:vehicle.id},token,"PATCH");
const plan=await api(`/api/v1/optimizar-rutas?fecha=${day}`,{},token);
const driver=await api("/api/v1/auth/ingresar",{correo:"conductor@distrirapido.pe",clave:"Conductor.2026"});
await api("/api/v1/pedidos/PERF-0/entrega",{operation_id:"performance-fixture-delivery-001",delivered_at:new Date().toISOString(),
  comprobante_data_url:"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAIAAAACCAIAAAD91JpzAAAAE0lEQVR4nGP8//8/AwMDEwMYAAAkBgMBXaJOiAAAAABJRU5ErkJggg=="},driver.access_token);
console.log(JSON.stringify({synthetic:true,day,orders:6,districts:3,delivered:1,plan:plan.metadata.id}));
