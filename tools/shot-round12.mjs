// Round twelve sheet shots: full page plus a 3x close-up of each card.
import { chromium } from "/home/rewis/.npm/_npx/9833c18b2d85bc59/node_modules/playwright-core/index.mjs";
import fs from "node:fs";

const exe = process.env.CHROME ?? "/home/rewis/.cache/ms-playwright/chromium-1260/chrome-linux64/chrome";
const FLAGS = ["--no-sandbox", "--disable-gpu-sandbox"];
const sheet = "/tmp/webcraft-site/logo-round12-sheet.html";
const out = "/tmp/webcraft-site/logo-round12-sheet.png";
const cardsDir = "/tmp/webcraft-site/round12-cards";
fs.mkdirSync(cardsDir, { recursive: true });

const browser = await chromium.launch({ executablePath: exe, headless: true, args: FLAGS });
const page = await browser.newPage({ viewport: { width: 1240, height: 900 } });
const errors = [];
page.on("pageerror", (e) => errors.push(String(e)));
page.on("console", (m) => { if (m.type() === "error") errors.push(m.text()); });
await page.goto("file://" + sheet, { waitUntil: "networkidle" });
const broken = await page.evaluate(() =>
  Array.from(document.images).filter((i) => !i.complete || i.naturalWidth === 0).map((i) => i.src));
if (broken.length) { console.error("BROKEN IMAGES:", broken); process.exit(1); }
const n = await page.evaluate(() => document.images.length);
await page.screenshot({ path: out, fullPage: true });
console.log(`OK full page, ${n} images, errors: ${errors.length ? errors.join(" | ") : "none"}`);

// close-ups: one shot per card at 3x so 32 px cells are honestly readable
const zoom = await browser.newPage({ viewport: { width: 1240, height: 900 }, deviceScaleFactor: 3 });
await zoom.goto("file://" + sheet, { waitUntil: "networkidle" });
const cards = await zoom.locator(".card, .refcard").all();
for (let i = 0; i < cards.length; i++) {
  await cards[i].screenshot({ path: `${cardsDir}/card-${i}.png`, scale: "device" });
}
console.log(`OK ${cards.length} card close-ups (device scale 3x)`);
await browser.close();
