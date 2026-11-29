import { spawnSync, spawn } from "node:child_process";
import { existsSync } from "node:fs";

const python = process.env.E2E_PYTHON || (process.platform === "win32" ? ".venv/Scripts/python.exe" : ".venv/bin/python");
if (!existsSync(python)) throw new Error("Instala el entorno con uv sync --extra dev --locked.");
const env = { ...process.env, DATABASE_URL: process.env.E2E_DATABASE_URL || "postgresql+asyncpg://ecologistica:local-verificacion@127.0.0.1:25436/ecologistica_e2e",
  ECOLOGISTICA_TEST_DISPOSABLE: "1", APP_ENVIRONMENT: "demo", ALLOW_DEMO_ACCOUNTS: "true", AUTH_BCRYPT_ROUNDS: "4", OSRM_BASE_URL: "" };
const seeded = spawnSync(python, ["-m", "scripts.e2e_database"], { env, stdio: "inherit" });
if (seeded.status !== 0) process.exit(seeded.status || 1);
const server = spawn(python, ["-m", "uvicorn", "app.main:app", "--host", "127.0.0.1", "--port", "18000"], { env, stdio: "inherit" });
for (const signal of ["SIGINT", "SIGTERM"]) process.on(signal, () => server.kill(signal));
server.on("exit", (code) => process.exit(code || 0));
