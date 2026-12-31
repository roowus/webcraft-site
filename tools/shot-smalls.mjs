// Zoomed pixel check: render every variant's 32 px small on both backgrounds
// at 4x device scale, in one tall strip, plus the reference.
import { chromium } from "/home/rewis/.npm/_npx/9833c18b2d85bc59/node_modules/playwright-core/index.mjs";
import os from "node:os";
import path from "node:path";

const exe = path.join(os.homedir(), ".cache/ms-playwright/chromium-1260/chrome-linux64/chrome");
const FLAGS = ["--no-sandbox", "--enable-unsafe-webgpu", "--enable-features=Vulkan",
  "--use-vulkan=native", "--use-angle=vulkan", "--disable-gpu-sandbox", "--ignore-gpu-blocklist"];

const files = ["globe-gap", "globe-gap-tight", "globe-gap-chunky", "globe-gap-fine",
  "globe-gap-pure", "globe-gap-bold", "globe-gap-tuned"];

const html = `<!doctype html><meta charset="utf-8"><body style="margin:0">
${files.map(f => `
<div style="display:flex;align-items:center;gap:12px;padding:8px 12px">
  <div style="font:11px monospace;color:#888;width:130px">${f}</div>
  <div style="background:#060a08;padding:6px"><img src="../logo/${f}.svg" style="width:32px;height:32px"></div>
  <div style="background:#ffffff;padding:6px"><img src="../logo/${f}.svg" style="width:32px;height:32px"></div>
  <div style="background:#060a08;padding:6px"><img src="../logo/${f}-white.svg" style="width:32px;height:32px"></div>
</div>`).join("")}
</body>`;

const browser = await chromium.launch({ executablePath: exe, headless: true, args: FLAGS });
const page = await browser.newPage({ viewport: { width: 560, height: 80 * files.length }, deviceScaleFactor: 4 });
const tmp = "/tmp/webcraft-site/tools/smalls-strip.html";
const { writeFileSync } = await import("node:fs");
writeFileSync(tmp, html);
await page.goto("file://" + tmp, { waitUntil: "networkidle" });
const broken = await page.evaluate(() =>
  Array.from(document.images).filter((i) => !i.complete || i.naturalWidth === 0).length);
if (broken) { console.error(`BROKEN IMAGES: ${broken}`); process.exit(1); }
await page.screenshot({ path: "/tmp/webcraft-site/logo-round-smalls-4x.png", fullPage: true });
console.log("wrote /tmp/webcraft-site/logo-round-smalls-4x.png");
await browser.close();
