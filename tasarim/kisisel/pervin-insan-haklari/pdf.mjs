import { createRequire } from 'module';
import path from 'path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(process.execPath, '../../lib/node_modules/playwright'));
const [, , html, out] = process.argv;
const b = await chromium.launch(); const p = await b.newPage();
await p.goto('file://' + path.resolve(html)); await p.evaluate(() => document.fonts.ready);
await p.pdf({ path: out, printBackground: true, preferCSSPageSize: true });
await b.close();
