// Rebuilds .github/images and the plugin icon. Needs Playwright, and Pillow for the GIFs.
//   node render.cjs && python3 gif.py
const { chromium } = require("playwright"), fs = require("fs"), path = require("path"), { ART } = require("./draw.js");
const here = f => path.join(__dirname, f), url = f => "file://" + here(f), images = f => here("../images/" + f);
const still = async (b, file, out, width, height) => { const p = await b.newPage({ viewport: { width, height }, deviceScaleFactor: 2 }); await p.goto(url(file)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200); await p.screenshot({ path: out }); };
const frames = async (b, name) => {
  const dir = here("frames/" + name); fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
  const p = await b.newPage({ viewport: { width: 640, height: 600 }, deviceScaleFactor: 2 }); await p.goto(url(name + ".html")); await p.evaluate(() => document.fonts.ready);
  const length = await p.evaluate(() => DUR), list = []; let last;
  for (let i = 0; i * 0.08 < length; i++) { await p.evaluate(t => render(t), i * 0.08); const shot = await p.screenshot();
    if (last && shot.equals(last)) { list.at(-1)[1] += 80; continue; } last = shot; const f = String(i).padStart(4, "0") + ".png"; fs.writeFileSync(path.join(dir, f), shot); list.push([f, 80]); }
  fs.writeFileSync(path.join(dir, "list.json"), JSON.stringify(list)); };
const tiles = async b => { const p = await b.newPage({ viewport: { width: 96, height: 96 }, deviceScaleFactor: 2 }); await p.goto(url("tile.html"));
  for (const n of Object.keys(ART)) { await p.evaluate(n => { document.body.innerHTML = frame(n); }, n); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(80); await p.screenshot({ path: images(n + ".png") }); } };
(async () => { const b = await chromium.launch(); await Promise.all([still(b, "hero.html", images("banner.png"), 1280, 640), still(b, "icon.html", here("../../.claude-plugin/icon.png"), 512, 512), tiles(b), frames(b, "audit"), frames(b, "ghost")]); await b.close(); })();
