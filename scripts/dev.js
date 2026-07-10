#!/usr/bin/env node
// Starts the database, runs migrations, then starts the backend and frontend.
// Cross-platform (Windows/macOS/Linux) — run with: npm run dev

const { spawn, spawnSync } = require("child_process");
const fs = require("fs");
const path = require("path");

const ROOT = path.join(__dirname, "..");
const BACKEND_DIR = path.join(ROOT, "backend");
const FRONTEND_DIR = path.join(ROOT, "frontend");
const IS_WIN = process.platform === "win32";

const VENV_PYTHON = path.join(
  BACKEND_DIR,
  "venv",
  IS_WIN ? "Scripts" : "bin",
  IS_WIN ? "python.exe" : "python"
);

function fail(message) {
  console.error(`\n[dev] ${message}`);
  console.error("[dev] See docs/milestone-1/windows-setup.md for setup steps.\n");
  process.exit(1);
}

if (!fs.existsSync(VENV_PYTHON)) {
  fail("Backend virtual environment not found (backend/venv). Run the one-time setup first.");
}
if (!fs.existsSync(path.join(FRONTEND_DIR, "node_modules"))) {
  fail("Frontend dependencies not installed (frontend/node_modules). Run the one-time setup first.");
}

const children = [];

function run(name, command, args, cwd) {
  // detached on POSIX makes the child a process-group leader, so we can kill
  // the whole tree (e.g. npm's vite grandchild) on shutdown, not just npm itself.
  const options = { cwd, shell: IS_WIN };
  if (!IS_WIN) options.detached = true;

  const child = spawn(command, args, options);
  children.push(child);

  const prefix = `[${name}]`;
  const print = (data) =>
    data
      .toString()
      .split("\n")
      .filter((line) => line.trim().length > 0)
      .forEach((line) => console.log(`${prefix} ${line}`));

  child.stdout?.on("data", print);
  child.stderr?.on("data", print);
  child.on("exit", (code) => {
    if (code && code !== 0) {
      console.error(`${prefix} exited with code ${code}`);
    }
  });

  return child;
}

function sleepSync(ms) {
  Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, ms);
}

function waitForMigrations() {
  const maxAttempts = 30;
  for (let attempt = 1; attempt <= maxAttempts; attempt++) {
    const result = spawnSync(VENV_PYTHON, ["-m", "alembic", "upgrade", "head"], {
      cwd: BACKEND_DIR,
      encoding: "utf-8",
    });
    if (result.status === 0) {
      console.log("[dev] Database is up to date.");
      return;
    }
    if (attempt === 1) {
      console.log("[dev] Waiting for the database to be ready...");
    }
    sleepSync(1000);
  }
  fail("Could not reach the database to run migrations. Is Docker Desktop running?");
}

console.log("[dev] Starting the database...\n");
run("db", "docker", ["compose", "up", "db"], ROOT);

waitForMigrations();

console.log("\n[dev] Starting backend and frontend. Press Ctrl+C to stop everything.\n");
run("api", VENV_PYTHON, ["-m", "uvicorn", "app.main:app", "--reload"], BACKEND_DIR);
run("web", "npm", ["run", "dev"], FRONTEND_DIR);

function killTree(child) {
  if (IS_WIN) {
    // /t kills the whole descendant tree (e.g. npm's vite grandchild), not just npm itself
    spawnSync("taskkill", ["/pid", String(child.pid), "/t", "/f"]);
  } else {
    try {
      process.kill(-child.pid, "SIGTERM"); // negative pid = whole process group
    } catch {
      child.kill();
    }
  }
}

function shutdown() {
  console.log("\n[dev] Stopping all services...");
  children.forEach(killTree);
  process.exit(0);
}

process.on("SIGINT", shutdown);
process.on("SIGTERM", shutdown);
