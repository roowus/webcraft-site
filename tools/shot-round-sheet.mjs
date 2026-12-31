// Screenshot the logo round sheet with headless chromium, full page.
import { chromium } from "/home/rewis/.npm/_npx/9833c18b2d85bc59/node_modules/playwright-core/index.mjs";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const exe = process.env.CHROME ?? path.join(os.homedir(), ".cache/ms-playwright/chromium-1260/chrome-linux64/chrome");
const FLAGS = ["--no-sandbox", "--enable-unsafe-webgpu", "--enable-features=Vulkan",
  "--use-vulkan=native", "--use-angle=vulkan", "--disable-gpu-sandbox", "--ignore-gpu-blocklist"];

const sheet = process.argv[2] ?? "/tmp/webcraft-site/logo-round-sheet.html";
const out = process.argv[3] ?? "/tmp/webcraft-site/logo-round-sheet.png";

const browser = await chromium.launch({ executablePath: exe, headless: true, args: FLAGS });
const page = await browser.newPage({ viewport: { width: 1240, height: 900 } });
const errors = [];
page.on("pageerror", (e) => errors.push(String(e)));
page.on("console", (m) => { if (m.type() === "error") errors.push(m.text()); });

await page.goto("file://" + sheet, { waitUntil: "networkidle" });
// Every image must have loaded; a broken path would render an empty card.
const broken = await page.evaluate(() =>
  Array.from(document.images).filter((i) => !i.complete || i.naturalWidth === 0).map((i) => i.src));
if (broken.length) { console.error("BROKEN IMAGES:", broken); process.exit(1); }
const n = await page.evaluate(() => document.images.length);
await page.screenshot({ path: out, fullPage: true });
console.log(`OK ${n} images, errors: ${errors.length ? errors.join(" | ") : "none"}`);
console.log("wrote " + out);
await browser.close();
