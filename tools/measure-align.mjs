// Measures hero shot-wrap alignment vs the section panels at named viewports.
// Usage: node measure-align.mjs http://localhost:8471/
import { chromium } from "/home/rewis/orca/projects/webcraft/scripts/ui-audit/node_modules/playwright-core/index.mjs";
import os from "node:os";
import fs from "node:fs";
import path from "node:path";

function findChromium() {
  const candidates = ["/usr/bin/chromium", "/usr/bin/chromium-browser", "/usr/bin/google-chrome",
    "/usr/bin/google-chrome-stable"];
  for (const c of candidates) if (fs.existsSync(c)) return c;
  const pwDir = path.join(os.homedir(), ".cache/ms-playwright");
  if (fs.existsSync(pwDir)) {
    for (const e of fs.readdirSync(pwDir)) {
      const p = path.join(pwDir, e, "chrome-linux/chrome");
      if (fs.existsSync(p)) return p;
    }
  }
  throw new Error("no chromium found");
}
const exe = findChromium();

const url = process.argv[2] ?? "http://localhost:8471/";
const browser = await chromium.launch({ executablePath: exe, headless: true, args: ["--no-sandbox"] });
const rows = [];
for (const vp of [390, 768, 1440, 2560]) {
  const page = await browser.newPage({ viewport: { width: vp, height: 900 } });
  await page.goto(url, { waitUntil: "load" });
  const m = await page.evaluate(() => {
    const r = (sel) => {
      const b = document.querySelector(sel).getBoundingClientRect();
      return { left: +b.left.toFixed(1), right: +b.right.toFixed(1) };
    };
    const shot = r(".shot");
    const feats = r(".features .shell");
    const how = r("#how .shell");
    const status = r(".status-panel");
    const dl = +(shot.left - feats.left).toFixed(1);
    const dr = +(feats.right - shot.right).toFixed(1);
    return { vw: window.innerWidth, shot, feats, how, status, dLeft: dl, dRight: dr };
  });
  rows.push(m);
  await page.close();
}
await browser.close();
for (const m of rows) {
  const ok = m.dLeft === 0 && m.dRight === 0
    && m.how.left === m.shot.left && m.how.right === m.shot.right
    && m.status.left === m.shot.left && m.status.right === m.shot.right;
  console.log(`${m.vw}px  shot[${m.shot.left},${m.shot.right}]  features[${m.feats.left},${m.feats.right}]  dL=${m.dLeft} dR=${m.dRight}  ${ok ? "ALIGNED" : "MISALIGNED"}`);
}
