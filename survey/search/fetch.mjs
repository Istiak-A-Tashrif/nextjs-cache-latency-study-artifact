// Headed Chrome: opens each paper page; the user solves any bot check / logs in.
// Saves the first PDF that is downloaded or loaded to OUT/<id>.pdf. Closing the tab skips a paper.
import { chromium } from 'playwright-core';
import fs from 'node:fs';
import path from 'node:path';

const OUT = process.argv[2];
const PROFILE = path.resolve('profile'); // throwaway Chrome profile
const PER_PAPER_MS = 6 * 60 * 1000;
const papers = [
  [20, 'https://doi.org/10.1109/access.2025.3647563'],
  [100, 'https://www.mdpi.com/2674-113X/4/3/20'],
  [195, 'https://www.mdpi.com/1999-5903/17/9/429'],
  [77, 'https://doi.org/10.1002/spe.70126'],
  [172, 'https://ijetcsit.org/index.php/ijetcsit/article/view/95'],
  [214, 'https://joiv.org/index.php/joiv/article/view/2143'],
  [261, 'https://journal.unm.ac.id/index.php/JESSI/article/view/11148'],
  [10, 'https://doi.org/10.55041/ijsrem61203'],
  [186, 'https://www.mfacademia.org/index.php/jcssa/article/view/277'],
];

// Make Chrome download PDFs instead of showing them inline.
fs.mkdirSync(path.join(PROFILE, 'Default'), { recursive: true });
const prefFile = path.join(PROFILE, 'Default', 'Preferences');
if (!fs.existsSync(prefFile)) fs.writeFileSync(prefFile, JSON.stringify({ plugins: { always_open_pdf_externally: true }, download: { prompt_for_download: false } }));

const log = (...a) => console.log(new Date().toISOString().slice(11, 19), ...a);
const isPdf = (buf) => buf && buf.length > 1000 && buf.subarray(0, 5).toString() === '%PDF-';

const ctx = await chromium.launchPersistentContext(PROFILE, { channel: 'chrome', headless: false, acceptDownloads: true, viewport: null });
for (const [id, url] of papers) {
  const target = path.join(OUT, `${id}.pdf`);
  if (fs.existsSync(target) && isPdf(fs.readFileSync(target))) { log(id, 'already have'); continue; }
  const page = await ctx.newPage();
  let done = false, closed = false;
  const save = (buf, how) => { if (!done && isPdf(buf)) { fs.writeFileSync(target, buf); done = true; log(id, 'SAVED via', how, buf.length, 'bytes'); } };
  ctx.on('page', (p) => p.on('download', async (d) => { try { save(fs.readFileSync(await d.path()), 'download(popup)'); } catch {} }));
  page.on('download', async (d) => { try { save(fs.readFileSync(await d.path()), 'download'); } catch (e) { log(id, 'download err', e.message); } });
  ctx.on('response', async (r) => { try { if ((r.headers()['content-type'] || '').includes('pdf')) save(await r.body(), 'response'); } catch {} });
  page.on('close', () => { closed = true; });
  log(id, 'OPEN', url, '- solve any check; I will try PDF links; close the tab to skip');
  try { await page.goto(url, { timeout: 90000 }); } catch (e) { log(id, 'goto:', e.message.split('\n')[0]); }
  const t0 = Date.now(); let clicks = 0;
  while (!done && !closed && Date.now() - t0 < PER_PAPER_MS) {
    await new Promise((r) => setTimeout(r, 5000));
    if (done || closed || clicks >= 3) continue;
    try {
      const link = page.locator('a[href*=".pdf"], a[href*="/pdf"], a.obj_galley_link.pdf, a:has-text("Download PDF"), a:has-text("PDF")').first();
      if (await link.count()) { clicks++; log(id, 'clicking', (await link.getAttribute('href')) || ''); await link.click({ timeout: 5000 }).catch(() => {}); }
    } catch {}
  }
  log(id, done ? 'DONE' : closed ? 'SKIPPED (tab closed)' : 'TIMEOUT');
  if (!closed) await page.close().catch(() => {});
}
log('ALL FINISHED');
await ctx.close();
