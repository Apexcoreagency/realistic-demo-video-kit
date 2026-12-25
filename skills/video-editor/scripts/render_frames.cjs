// Render the HTML overlay frame by frame into transparent PNGs (30 fps).
// Usage: node render_frames.cjs <overlay.html> <startFrame> <endFrame> <outDir> [captions.json]
// overlay.html must define render(t) that fills #root for time t (seconds); "__CAPS__" is replaced by captions.json.
// Identical frames are copied instead of re-rendered; every <img> is decoded before each screenshot (no flicker).
// Split long videos into chunks and run them one after another (parallel launches can race and exit early).
let chromium;
const fs = require("fs"), path = require("path"), { pathToFileURL } = require("url");
// Find Playwright: next to the job, installed for the whole computer (npm install -g playwright), or a known tools folder.
const tries = ["playwright"];
try { tries.push(path.join(require("child_process").execSync("npm root -g", { encoding: "utf8" }).trim(), "playwright")); } catch {}
tries.push("/opt/node-tools/node_modules/playwright");
for (const m of tries) {
  try { ({ chromium } = require(m)); break; } catch {}
}
if (!chromium) {
  console.error("Playwright not found. Run: npm install -g playwright   then: npx playwright install chromium");
  process.exit(1);
}
const [, , htmlFile, startF, endF, outDir, capsFile] = process.argv;
(async () => {
  let html = fs.readFileSync(htmlFile, "utf8");
  html = html.replace("__CAPS__", capsFile ? fs.readFileSync(capsFile, "utf8") : "[]");
  const tmp = path.join(path.dirname(path.resolve(htmlFile)), "_render.html");
  fs.writeFileSync(tmp, html);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto(pathToFileURL(tmp).href);
  await p.evaluate(() => document.fonts.ready);
  fs.mkdirSync(outDir, { recursive: true });
  let last = null, lastFile = null;
  for (let n = +startF; n < +endF; n++) {
    const h = await p.evaluate(async (t) => {
      render(t);
      await Promise.all([...document.images].map(i => i.complete && i.naturalWidth ? 1 : i.decode().catch(() => 0)));
      return document.getElementById("root").innerHTML;
    }, n / 30);
    const file = path.join(outDir, `f${String(n).padStart(5, "0")}.png`);
    if (h === last && lastFile) { fs.copyFileSync(lastFile, file); continue; }
    await p.screenshot({ path: file, omitBackground: true });
    last = h; lastFile = file;
  }
  await b.close();
})();
