import { launch } from "chrome-launcher";
import lighthouse from "lighthouse";
import puppeteer from "puppeteer-core";
import { mkdir, writeFile, rm } from "node:fs/promises";
import { resolve, sep } from "node:path";
import { randomUUID } from "node:crypto";

const base = process.env.AUDIT_BASE_URL ?? "http://127.0.0.1:18082";
if (!["localhost", "127.0.0.1", "[::1]"].includes(new URL(base).hostname)) throw new Error("La auditoría usa exclusivamente el entorno local de pruebas.");
const output = resolve(process.env.AUDIT_OUTPUT ?? ".runtime/browser-performance");
if (!output.startsWith(process.cwd()+sep)) throw new Error("AUDIT_OUTPUT debe estar dentro del proyecto.");
const runs = Number(process.env.AUDIT_RUNS ?? 3);
if (!Number.isInteger(runs) || runs < 1 || runs > 10) throw new Error("AUDIT_RUNS debe estar entre 1 y 10.");
const targets = [
  { name: "login", path: "/ingresar" },
  // Dashboard y mapa de rutas pertenecen a la misma pantalla de despacho.
  { name: "dashboard-mapa", path: "/", role: "operador" },
  { name: "pedidos", path: "/pedidos", role: "operador" },
  { name: "flota", path: "/flota", role: "admin" },
  { name: "conductor", path: "/conductor", role: "conductor" },
];
await mkdir(output, {recursive:true});
const records=[];
for (const target of targets) for (let run=1; run<=runs; run++) {
  const profile=resolve(output,`profile-${target.name}-${run}-${randomUUID()}`);
  await mkdir(profile,{recursive:true});
  const chrome=await launch({chromePath:process.env.CHROME_PATH,userDataDir:profile,
    chromeFlags:["--headless=new","--no-sandbox","--disable-dev-shm-usage"]});
  let browser;
  try {
    browser=await puppeteer.connect({browserURL:`http://127.0.0.1:${chrome.port}`});
    const page=(await browser.pages())[0] ?? await browser.newPage();
    if (target.role) {
      const passwords={operador:"Operador.2026",admin:"Admin.2026",conductor:"Conductor.2026"};
      const response=await fetch(`${base}/api/v1/auth/ingresar`,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({
        correo:`${target.role}@distrirapido.pe`,clave:passwords[target.role]})});
      if (!response.ok) throw new Error(`Autenticación de ${target.name}: HTTP ${response.status}`);
      const result=await response.json();
      const exp=JSON.parse(Buffer.from(result.access_token.split('.')[1],"base64url").toString()).exp*1000;
      await page.evaluateOnNewDocument(({session,origin})=>{
        if (location.origin===origin) sessionStorage.setItem("eco-sesion",JSON.stringify(session));
      },{session:{token:result.access_token,usuario:result.usuario,exp},origin:new URL(base).origin});
    }
    const result=await lighthouse(`${base}${target.path}`,{port:chrome.port,logLevel:"error",
      output:["html","json"],onlyCategories:["performance","accessibility","best-practices"],
      disableStorageReset:true},undefined,page);
    if (!result || result.lhr.runtimeError) throw new Error(JSON.stringify(result?.lhr.runtimeError));
    const lhr=result.lhr;
    if (new URL(lhr.finalDisplayedUrl).pathname!==target.path) throw new Error(`Redirección inesperada al auditar ${target.name}`);
    const name=`${target.name}-${run}`;
    await writeFile(resolve(output,`${name}.html`),result.report[0]);
    await writeFile(resolve(output,`${name}.json`),result.report[1]);
    const audit=lhr.audits;
    const record={screen:target.name,run,lighthouse:lhr.lighthouseVersion,fetchTime:lhr.fetchTime,
      performance:lhr.categories.performance.score*100,accessibility:lhr.categories.accessibility.score*100,
      fcp_ms:audit["first-contentful-paint"].numericValue,lcp_ms:audit["largest-contentful-paint"].numericValue,
      observed_lcp_ms:audit.metrics.details.items[0].observedLargestContentfulPaint,
      tbt_ms:audit["total-blocking-time"].numericValue,cls:audit["cumulative-layout-shift"].numericValue,
      bytes:audit["total-byte-weight"].numericValue,requests:audit["network-requests"].details.items.length,
      failed_requests:audit["network-requests"].details.items.filter(x=>x.statusCode>=400).map(x=>({url:x.url,status:x.statusCode}))};
    records.push(record);
    await writeFile(resolve(output,"summary.json"),JSON.stringify(records,null,2));
    console.log(JSON.stringify(record));
  } finally {
    await browser?.disconnect();
    await chrome.kill();
    if (!profile.startsWith(output+sep)) throw new Error("Directorio temporal inesperado.");
    await rm(profile,{recursive:true,force:true,maxRetries:10,retryDelay:200});
  }
}
if (records.some(x=>x.accessibility<100 || (x.screen==="login" && x.performance<80))) process.exitCode=1;
