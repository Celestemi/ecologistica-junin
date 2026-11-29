import { test, expect } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";
import { seed, login, plan, delivery } from "./fixtures";

test.beforeEach(seed);

test("26 · reflow a 320 px y ampliación de interfaces", async ({browser,baseURL,request}, info) => {
  await plan(request);
  const observations=[];
  for (const path of ["/ingresar", "/", "/pedidos", "/flota", "/conductor"]) {
    const context=await browser.newContext({baseURL,timezoneId:"America/Lima"});
    const page=await context.newPage();
    if (path!=="/ingresar") await login(page,path==="/conductor" ? "conductor" : "operador");
    for (const zoom of [1,2,4]) {
      // WCAG reflow: un viewport de 1280 px al 400 % equivale a 320 CSS px.
      await page.setViewportSize({width: 1280/zoom,height:960});
      await page.goto(path);
      await expect(page.getByRole("heading",{level:1})).toBeVisible();
      const snapshot=await page.locator("body").ariaSnapshot();
      expect(snapshot).toContain("heading");
      const overflow=await page.evaluate(() => [...document.querySelectorAll<HTMLElement>("button,input,select,a[href]")]
        .filter(el => el.getClientRects().length && !el.closest('.leaflet-container, [role="dialog"]')
          && el.getBoundingClientRect().width && el.getBoundingClientRect().right>innerWidth+2)
        .map(el=>el.textContent?.trim() || el.getAttribute("aria-label") || el.tagName));
      observations.push({path,zoom,overflow});
      expect(overflow,`${path} ampliación ${zoom}`).toEqual([]);
    }
    await context.close();
  }
  await info.attach("reflow-y-ampliacion",{body:JSON.stringify(observations,null,2),contentType:"application/json"});
});

test("27 · sincronización tras recuperar el backend y reconectar WebSocket", async ({page,request}) => {
  await plan(request);
  await page.addInitScript(() => {
    const Native=window.WebSocket;
    const sockets: WebSocket[]=[];
    (window as unknown as {testSockets:WebSocket[]}).testSockets=sockets;
    window.WebSocket=class extends Native {constructor(url:string | URL,protocols?:string|string[]){super(url,protocols);sockets.push(this);}};
  });
  await login(page,"conductor");
  await expect.poll(()=>page.evaluate(()=>(window as unknown as {testSockets:WebSocket[]}).testSockets.some(s=>s.readyState===1))).toBeTruthy();
  await page.route("**/api/v1/pedidos/*/entrega", route=>route.fulfill({status:503,json:{detail:"Interrupción controlada de backend"}}));
  await delivery(page);
  await expect(page.getByText("1 pendiente(s) de sincronización",{exact:true})).toBeVisible();
  await page.unroute("**/api/v1/pedidos/*/entrega");
  await page.evaluate(()=>(window as unknown as {testSockets:WebSocket[]}).testSockets.forEach(s=>s.close()));
  await expect(page.getByText("Entregas pendientes sincronizadas.")).toBeVisible();
  await page.reload();
  await expect(page.getByText("1 de 3 entregas",{exact:true})).toBeVisible();
});

test("28 · sesión caducada conserva la entrega hasta reautenticar", async ({page,context,request}) => {
  await plan(request); await login(page,"conductor");
  await expect(page.getByRole("button",{name:"Confirmar entrega",exact:true})).toBeVisible();
  await context.setOffline(true); await delivery(page);
  await expect(page.getByText("1 pendiente(s) de sincronización",{exact:true})).toBeVisible();
  await page.evaluate(()=>{const s=JSON.parse(sessionStorage.getItem("eco-sesion")!);s.token="sesion-invalida-de-prueba";sessionStorage.setItem("eco-sesion",JSON.stringify(s));});
  await context.setOffline(false); await page.evaluate(()=>window.dispatchEvent(new Event("online")));
  await expect(page).toHaveURL(/ingresar/);
  await login(page,"conductor");
  await expect(page.getByText("1 de 3 entregas",{exact:true})).toBeVisible();
});

test("29 · teclado, errores accesibles y alternativa del mapa", async ({page,request},info) => {
  await plan(request);
  await page.goto("/ingresar");
  await page.getByLabel("Correo",{exact:true}).focus();
  await page.keyboard.type("operador@distrirapido.pe"); await page.keyboard.press("Tab");
  await page.keyboard.type("Operador.2026"); await page.keyboard.press("Tab"); await page.keyboard.press("Enter");
  await expect(page.getByRole("heading",{name:"Control de ruta"})).toBeVisible();
  const table=page.getByRole("button",{name:"Vista tabular",exact:true});
  await table.focus(); await page.keyboard.press("Enter");
  const stop=page.getByRole("button",{name:/Cliente demostración 1.*seleccionar parada/}).first();
  await stop.focus();await page.keyboard.press("Enter");
  await expect(page.getByText("Cliente demostración 1",{exact:true}).first()).toBeVisible();
  const result=await new AxeBuilder({page}).withTags(["wcag2a","wcag2aa","wcag21aa","wcag22aa"]).analyze();
  expect(result.violations).toEqual([]);
  await info.attach("arbol-accesible-tabla",{body:await page.locator("body").ariaSnapshot(),contentType:"text/plain"});
});
