# EcoLogística Huancayo

Plataforma académica de distribución de última milla para DistriRápido S.A.C. en Huancayo, El Tambo y Chilca. Utiliza FastAPI, React/Vite, PostgreSQL/PostGIS, Leaflet/OpenStreetMap y un algoritmo genético propio para VRPTW y Green VRP. OSRM es opcional; los resultados geodésicos se identifican como aproximaciones.

[![CI](https://github.com/Celestemi/ecologistica-junin/actions/workflows/ci.yml/badge.svg)](https://github.com/Celestemi/ecologistica-junin/actions/workflows/ci.yml)
[![Tests](https://github.com/Celestemi/ecologistica-junin/actions/workflows/tests.yml/badge.svg)](https://github.com/Celestemi/ecologistica-junin/actions/workflows/tests.yml)
[![Deploy](https://github.com/Celestemi/ecologistica-junin/actions/workflows/deploy-production.yml/badge.svg)](https://github.com/Celestemi/ecologistica-junin/actions/workflows/deploy-production.yml)

## Instalación y ejecución local

Requisitos: Docker Desktop o Docker Engine con Compose. Para desarrollo: Node 22 o posterior, Python 3.11 o posterior y uv.

```powershell
docker compose up -d --build db backend frontend
```

Aplicación: http://localhost:8080. API: http://localhost:8000/docs. Salud: `/health` y `/health/db`. Compose conserva PostgreSQL en un volumen; no se necesita eliminarlo para actualizar el código. La semilla y las cuentas visibles en el ingreso se limitan al entorno de demostración.

Para ejecutar fuera de Docker:

```powershell
uv sync --locked --extra dev
npm.cmd ci
Copy-Item .env.example .env
docker compose up -d db
uv run python -m app.db.init_db
uv run uvicorn app.main:app --host 127.0.0.1 --port 8000
```

En otra terminal: `npm.cmd run dev`. La interfaz se abre en http://localhost:5173 y utiliza el proxy hacia la API. Las variables disponibles se describen en `.env.example`; no deben subirse credenciales al repositorio.

## Pruebas y calidad

```powershell
npm.cmd run lint
npm.cmd run test:coverage
npm.cmd run build
node --test scripts/test-service-worker.mjs
uv run ruff check app tests scripts --select E9,F63,F7,F82
uv run bandit -r app -ll
uv run python scripts/check-document-links.py
```

Las pruebas de persistencia requieren PostGIS descartable, separado de la base de operación. Ejemplo local:

```powershell
docker run -d --name ecologistica-pruebas --tmpfs /var/lib/postgresql/data:rw -e POSTGRES_USER=ecologistica -e POSTGRES_PASSWORD=local-verificacion -e POSTGRES_DB=ecologistica_test -p 127.0.0.1:25436:5432 postgis/postgis:15-3.4
$env:DATABASE_URL='postgresql+asyncpg://ecologistica:local-verificacion@127.0.0.1:25436/ecologistica_test'
$env:ECOLOGISTICA_TEST_DISPOSABLE='1'
$env:EN001_WRITE='0'
uv run pytest --cov-report=xml:coverage.xml
```

Playwright crea y restaura exclusivamente `ecologistica_e2e` en esa instancia. Para otro servidor descartable se configura `E2E_DATABASE_URL`, con ese mismo nombre de base.

```powershell
npx.cmd playwright install chromium firefox webkit
npm.cmd run build
npm.cmd run e2e
```

Reportes: `playwright-report/`, `test-results/`, `coverage.xml` y `coverage/frontend/`. SonarQube importa XML y LCOV mediante `sonar-project.properties`; requiere `SONAR_HOST_URL` y `SONAR_TOKEN`. Los umbrales de cobertura se mantienen en 80 % sin excluir módulos de producción.

## Operación y demostración

El operador carga CSV/Excel desde Pedidos, valida coordenadas y ventanas, genera rutas y consulta mapa o tabla. En Flota asigna conductores y descarga la hoja PDF por vehículo y jornada. El conductor confirma con firma o fotografía; durante desconexiones conserva la operación en IndexedDB y sincroniza al reconectar. Una avería se registra desde Despacho y redistribuye los pendientes conservando las entregas completadas.

Los pedidos de demostración se encuentran en `demo/pedidos.csv`; se importan seleccionando la fecha del ensayo. Clientes, cargas y condiciones son sintéticos. El recorrido de diez minutos debe ensayarse con los integrantes: ingreso y flota (2 min), importación y optimización (2 min), mapa y entrega offline (2 min), incidente y reasignación (2 min), indicadores y exportaciones (2 min).

Las metas de ahorro se evalúan frente a una línea base comparable. Una ruta factible puede no alcanzar 15 % de distancia o 10 % de CO₂; el sistema no fuerza esos porcentajes. La equivalencia en Quinuales es referencial y no acredita árboles plantados.

## Despliegue

Los workflows independientes son `ci.yml`, `tests.yml`, `green-audit.yml` y `deploy-production.yml`. El despliegue depende de calidad y pruebas aprobadas; se habilita con `PRODUCTION_ENABLED=true` en el repositorio y el entorno protegido `production`.

El servidor debe tener Docker/Compose, `/opt/ecologistica`, certificados y `.env.production` provisionados. Secrets de GitHub: `PRODUCTION_SSH_KEY`, `PRODUCTION_KNOWN_HOSTS` y `PRODUCTION_SSH_TARGET`. Variable `PRODUCTION_HEALTH_URL`: endpoint HTTPS público de salud. SonarQube utiliza `SONAR_ENABLED=true`, `SONAR_HOST_URL` y `SONAR_TOKEN`.

La configuración de producción está en `docker-compose.production.yml`; exige contraseña de base, clave JWT fuerte, CORS explícito y rutas de certificados. No publica PostgreSQL ni Uvicorn. Las migraciones se ejecutan antes del arranque y el script conserva una copia lógica previa cuando ya existe la base. La primera cuenta administradora se crea con `scripts/create_admin.py` dentro del contenedor. Las cuentas posteriores se gestionan mediante la API de personal con permisos de administrador.

No se acredita un despliegue público, revisión por un par ni aceptación de stakeholders hasta disponer de sus evidencias. Los resultados técnicos se consignan en los entregables de los sprints.

## Estructura

- `app/`: API, servicios, modelos, migraciones y motor.
- `src/` y `public/`: interfaz y soporte offline.
- `backend/` y `frontend/`: imágenes y proxy.
- `tests/` y `e2e/`: pruebas automatizadas.
- `scripts/`: instalación, comprobaciones y despliegue.
- `docs/`: entregables académicos.

## Documentación

Las carpetas por sprint evitan sobrescribir entregables de nombre idéntico. Se conserva la estructura existente `03 Implementación`, corrigiendo la errata «Inplementación» de la consigna. El catálogo comprende 43 entregables Markdown: 13 de inicio, 4 de planificación, 19 de implementación y 7 de cierre. La consigna de arquitectura enumera ocho documentos; el archivo 02 no está incluido en los HTML recibidos.


### 01 Inicio

- [01. Selección del enfoque del proyecto V_1_0_0](docs/01%20Inicio/01.%20Selecci%C3%B3n%20del%20enfoque%20del%20proyecto%20V_1_0_0.md)
- [02. Acta de constitución V_1_0_0](docs/01%20Inicio/02.%20Acta%20de%20constituci%C3%B3n%20V_1_0_0.md)
- [03. Declaración de la visión V_1_0_0](docs/01%20Inicio/03.%20Declaraci%C3%B3n%20de%20la%20visi%C3%B3n%20V_1_0_0.md)
- [04. Registro_de_Supuestos_y_Restricciones_EcoLogistica_Huancayo_V1.0.0](docs/01%20Inicio/04.%20Registro_de_Supuestos_y_Restricciones_EcoLogistica_Huancayo_V1.0.0.md)
- [05. Registro de interesados V_1_0_0](docs/01%20Inicio/05.%20Registro%20de%20interesados%20V_1_0_0.md)
- [06. Requisitos funcionales V_1_0_0](docs/01%20Inicio/06.%20Requisitos%20funcionales%20V_1_0_0.md)
- [07. Requisitos no funcionales V_1_0_0](docs/01%20Inicio/07.%20Requisitos%20no%20funcionales%20V_1_0_0.md)
- [08. Usuarios V_1_0_3](docs/01%20Inicio/08.%20Usuarios%20V_1_0_3.md)
- [09. Reglas de negocio V_1_0_4](docs/01%20Inicio/09.%20Reglas%20de%20negocio%20V_1_0_4.md)
- [10. Stack tecnológico V_1_0_3](docs/01%20Inicio/10.%20Stack%20tecnol%C3%B3gico%20V_1_0_3.md)
- [11. Base de datos V_1_0_3](docs/01%20Inicio/11.%20Base%20de%20datos%20V_1_0_3.md)
- [12. Modelo C4 V_1_0_6](docs/01%20Inicio/12.%20Modelo%20C4%20V_1_0_6.md)
- [13. Restricciones V_1_0_4](docs/01%20Inicio/13.%20Restricciones%20V_1_0_4.md)

### 02 Planificacion

- [01_transformando_a_agil_v_1_0_0](docs/02%20Planificacion/01_transformando_a_agil_v_1_0_0.md)
- [02 Artefactos Jira V_1_0_0](docs/02%20Planificacion/02%20Artefactos%20Jira%20V_1_0_0.md)
- [03_registro_de_riesgos_v_1_0_0](docs/02%20Planificacion/03_registro_de_riesgos_v_1_0_0.md)
- [04_presupuesto_del_proyecto_v_1_0_0](docs/02%20Planificacion/04_presupuesto_del_proyecto_v_1_0_0.md)

### 03 Implementación/reduccion del impacto ambiental

- [01 Informe de reduccion del impacto ambiental V_1_0_0](docs/03%20Implementaci%C3%B3n/reduccion%20del%20impacto%20ambiental/01%20Informe%20de%20reduccion%20del%20impacto%20ambiental%20V_1_0_0.md)
- [02 Estandares Ingenieria de software V_1_0_0](docs/03%20Implementaci%C3%B3n/reduccion%20del%20impacto%20ambiental/02%20Estandares%20Ingenieria%20de%20software%20V_1_0_0.md)

### 03 Implementación/Sprint 1

- [01_informe_de_estado_del_proyecto_v_1_0_1](docs/03%20Implementaci%C3%B3n/Sprint%201/01_informe_de_estado_del_proyecto_v_1_0_1.md)
- [02_registro_de_impedimentos_v_1_0_1](docs/03%20Implementaci%C3%B3n/Sprint%201/02_registro_de_impedimentos_v_1_0_1.md)
- [03_revision_del_sprint_v_1_0_1](docs/03%20Implementaci%C3%B3n/Sprint%201/03_revision_del_sprint_v_1_0_1.md)
- [04_retrospectiva_del_sprint_V_1_0_1](docs/03%20Implementaci%C3%B3n/Sprint%201/04_retrospectiva_del_sprint_V_1_0_1.md)

### 03 Implementación/Sprint 2

- [01_informe_de_estado_del_proyecto_v_1_0_0](docs/03%20Implementaci%C3%B3n/Sprint%202/01_informe_de_estado_del_proyecto_v_1_0_0.md)
- [02_registro_de_impedimentos_v_1_0_0](docs/03%20Implementaci%C3%B3n/Sprint%202/02_registro_de_impedimentos_v_1_0_0.md)
- [03_revision_del_sprint_v_1_0_0](docs/03%20Implementaci%C3%B3n/Sprint%202/03_revision_del_sprint_v_1_0_0.md)
- [04_retrospectiva_del_sprint_v_1_0_0](docs/03%20Implementaci%C3%B3n/Sprint%202/04_retrospectiva_del_sprint_v_1_0_0.md)

### 03 Implementación/Sprint 3

- [01 Revisión del Sprint V_1_0_0](docs/03%20Implementaci%C3%B3n/Sprint%203/01%20Revisi%C3%B3n%20del%20Sprint%20V_1_0_0.md)
- [02 Retrospectiva del Sprint V_1_0_0](docs/03%20Implementaci%C3%B3n/Sprint%203/02%20Retrospectiva%20del%20Sprint%20V_1_0_0.md)
- [03 Calidad de código V_1_0_0](docs/03%20Implementaci%C3%B3n/Sprint%203/03%20Calidad%20de%20c%C3%B3digo%20V_1_0_0.md)
- [04 OWASP V_1_0_0](docs/03%20Implementaci%C3%B3n/Sprint%203/04%20OWASP%20V_1_0_0.md)
- [05 WCAG V_1_0_0](docs/03%20Implementaci%C3%B3n/Sprint%203/05%20WCAG%20V_1_0_0.md)

### 03 Implementación/Sprint 4

- [01 Revisión del Sprint V_1_0_0](docs/03%20Implementaci%C3%B3n/Sprint%204/01%20Revisi%C3%B3n%20del%20Sprint%20V_1_0_0.md)
- [02 Retrospectiva del Sprint V_1_0_0](docs/03%20Implementaci%C3%B3n/Sprint%204/02%20Retrospectiva%20del%20Sprint%20V_1_0_0.md)
- [03 Analisis PlayWrigth V_1_0_0](docs/03%20Implementaci%C3%B3n/Sprint%204/03%20Analisis%20PlayWrigth%20V_1_0_0.md)
- [04 Usabilidad V_1_0_0](docs/03%20Implementaci%C3%B3n/Sprint%204/04%20Usabilidad%20V_1_0_0.md)

### 04 Cierre

- [01 Reporte de Estado V_1_0_0](docs/04%20Cierre/01%20Reporte%20de%20Estado%20V_1_0_0.md)
- [02 Reporte de Variación V_1_0_0](docs/04%20Cierre/02%20Reporte%20de%20Variaci%C3%B3n%20V_1_0_0.md)
- [03 Reporte de Análisis de Valor Ganado - EVM V_1_0_0](docs/04%20Cierre/03%20Reporte%20de%20An%C3%A1lisis%20de%20Valor%20Ganado%20-%20EVM%20V_1_0_0.md)
- [04 Tableros de Control - Híbridos V_1_0_0](docs/04%20Cierre/04%20Tableros%20de%20Control%20-%20H%C3%ADbridos%20V_1_0_0.md)
- [05 Radiadores de Información V_1_0_0](docs/04%20Cierre/05%20Radiadores%20de%20Informaci%C3%B3n%20V_1_0_0.md)
- [06 Reporte Final del Proyecto V_1_0_0](docs/04%20Cierre/06%20Reporte%20Final%20del%20Proyecto%20V_1_0_0.md)
- [07 Reporte Final de Lecciones Aprendidas V_1_0_0](docs/04%20Cierre/07%20Reporte%20Final%20de%20Lecciones%20Aprendidas%20V_1_0_0.md)

## Equipo del proyecto

* **Project Manager (PM)**: Nikole Celeste Bastidas Vilca
* **Software Architect & Lead Dev**: Dante Edgar Chuquirachi Martinez
* **DevOps & Data Engineer**: Hernan Anibal Osorio Diaz
* **Calidad y desarrollo backend**: Geraldine Paola Gómez Toribio
* **Frontend Developer**: BryanY29
