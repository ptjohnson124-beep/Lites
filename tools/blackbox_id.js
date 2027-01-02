// BlackBox Register ID cards, in the look of ledger/BLACKBOX_LEDGER.html.
// Run from the repo root:  node tools/blackbox_id.js <fonts-dir>
// <fonts-dir> holds the unpacked @fontsource packages for UnifrakturMaguntia,
// Oswald and IBM Plex Mono (`npm pack`, then untar each into its own folder).
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');

const CARDS = {
  f4th3r: {
    sprite: 'sprites/f4th3r/ref/f4th3r_base_take2.png', face: [455, 378, 595, 544],
    rank: '5', grade: 'S', name: 'F4TH3R', epithet: 'Cairn Ritter', trade: 'Ritter · Haus Kraneir',
    kills: 'ungezählt', verge: '—', status: 'AKTIV', rating: 4.8,
  },
  merov: {
    sprite: 'sprites/merov/ref/merov_base_take2.png', face: [436, 80, 596, 270],
    photo: 'sprites/merov/ref/merov_base_APPROVED.png',
    rank: '144', grade: 'B', name: 'MEROV', epithet: 'the Laughing Merc, retired-ish',
    trade: 'formerly Surveillance / Merc Control', kills: '1.877', verge: 'TOTAL', status: 'REFORMIERT', rating: 3.2,
  },
  jamie: {
    sprite: 'sprites/jamie/ref/jamie_painted.png', face: [790, 266, 1270, 852],
    rank: '7777', grade: 'B', name: 'JAMIE', epithet: 'glasses stay ON',
    trade: 'Tools, Fabrication, formerly Everything', kills: '203', verge: '—', status: 'HALBRUHESTAND', rating: 4.4,
  },
};

const fontsDir = process.argv[2];
function face(family, pkg, weight) {
  const dir = fs.readdirSync(fontsDir).find(d => d.startsWith('fontsource-' + pkg) && !d.endsWith('.tgz'));
  const file = path.join(fontsDir, dir, 'package/files', `${pkg}-latin-${weight}-normal.woff2`);
  return `@font-face{font-family:'${family}';font-weight:${weight};` +
    `src:url(data:font/woff2;base64,${fs.readFileSync(file).toString('base64')})}`;
}
const png = f => 'data:image/png;base64,' + fs.readFileSync(f).toString('base64');
const size = f => { const b = fs.readFileSync(f); return [b.readUInt32BE(16), b.readUInt32BE(20)]; };

const SEAL = `<svg viewBox="0 0 100 100">
 <polygon points="50,4 90,27 90,73 50,96 10,73 10,27" fill="#101014" stroke="#c8102e" stroke-width="4"/>
 <polygon points="50,14 81,32 81,68 50,86 19,68 19,32" fill="none" stroke="#3a3a42" stroke-width="1.5"/>
 <circle cx="50" cy="46" r="13" fill="none" stroke="#e8e4da" stroke-width="3"/>
 <circle cx="45" cy="44" r="2.4" fill="#e8e4da"/><circle cx="55" cy="44" r="2.4" fill="#e8e4da"/>
 <path d="M44 52 q6 5 12 0" stroke="#e8e4da" stroke-width="2.2" fill="none"/>
 <line x1="34" y1="66" x2="66" y2="66" stroke="#c8102e" stroke-width="3"/>
 <line x1="38" y1="72" x2="62" y2="72" stroke="#c8102e" stroke-width="2"/>
 <text x="50" y="29" text-anchor="middle" font-family="Plex" font-weight="700" font-size="8" fill="#c9a227">BLACKBOX</text>
</svg>`;

function barcode() {
  const w = [1,2,1,1,3,1,2,1,1,2,1,3,1,2,2,1,1,3,1,2,1,1,2,1,3,1,1,2,1,2];
  let x = 0, out = '';
  for (let i = 0; x < 210; i++) { const v = w[i % w.length] * 4; out += `<rect x="${x}" width="${v}" height="40"/>`; x += v + 4; }
  return `<svg width="210" height="40" fill="#e8e4da">${out}</svg>`;
}

function html(c) {
  const src = c.photo || c.sprite, [W, H] = size(src), [x0, y0, x1] = c.face;
  const k = 262 / (x1 - x0);
  const green = c.status === 'AKTIV';
  const stars = '★'.repeat(Math.round(c.rating)) + '☆'.repeat(5 - Math.round(c.rating));
  const outline = 'polygon(0 0,88% 0,100% 8.5%,100% 100%,0 100%)';
  return `<style>
${face('Frak', 'unifrakturmaguntia', 400)}${face('Disp', 'oswald', 700)}${face('Disp', 'oswald', 500)}
${face('Plex', 'ibm-plex-mono', 500)}${face('Plex', 'ibm-plex-mono', 700)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:600px;height:840px;background:transparent}
.o{width:600px;height:840px;background:#c8102e;clip-path:${outline};position:relative}
.i{position:absolute;inset:13px;background:#0a0a0c;clip-path:${outline};color:#e8e4da;font-family:Plex}
.i::after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,transparent 0 5px,rgba(255,255,255,.035) 5px 6px)}
.a{position:absolute;white-space:nowrap}
.l{font:700 17px Plex;letter-spacing:.16em;color:#9a958a}
</style><div class="o"><div class="i">
<div class="a" style="left:222px;top:12px;width:130px;height:22px;border:5px solid #9a958a;border-radius:12px;background:#000"></div>
<div class="a" style="left:18px;top:46px;width:138px;height:138px">${SEAL}</div>
<div class="a" style="left:166px;top:46px;font:400 56px Frak">Tötungsregister</div>
<div class="a" style="left:166px;top:106px;font:400 48px Frak;color:#ff2442">der Wüste</div>
<div class="a" style="left:168px;top:166px;font:500 16.5px Plex;color:#9a958a">BLACKBOX ENFORCEMENT DIVISION</div>
<div class="a" style="left:22px;right:22px;top:196px;height:7px;background:#c8102e"></div>

<div class="a" style="left:24px;top:222px;width:272px;height:332px;border:5px solid #e8e4da;overflow:hidden;background:#f4f4f4">
 <img src="${png(src)}" style="position:absolute;width:${W * k}px;height:${H * k}px;left:${-x0 * k}px;top:${-y0 * k}px"></div>
<div class="a l" style="left:320px;width:234px;top:218px;text-align:center;color:#c9a227">RANG</div>
<div class="a" style="left:320px;width:234px;top:232px;text-align:center;font:700 ${c.rank.length > 3 ? 112 : 150}px/${c.rank.length > 3 ? 1.5 : 1.1} Disp">${c.rank}</div>
<div class="a" style="left:342px;width:190px;top:408px;height:146px;border:6px solid #c9a227;text-align:center">
 <div class="l" style="color:#c9a227;margin-top:6px">CAIRN</div>
 <div style="font:700 92px/1 Disp;color:#e8c968">${c.grade}</div></div>

<div class="a" style="left:0;right:0;top:560px;text-align:center;font:700 92px/1.15 Disp;letter-spacing:.06em">${c.name}</div>
<div class="a" style="left:0;right:0;top:668px;text-align:center;font:500 23px Plex;color:#e8c968">„${c.epithet}“</div>
${[['TÖTUNGEN', c.kills, '#ff2442'], ['VERGE', c.verge, c.verge === '—' ? '#9a958a' : '#ff2442'],
   ['STATUS', c.status, green ? '#3ce88a' : '#e8c968']].map(([l, v, col], i) => `
<div class="a" style="left:${24 + i * 180}px;width:170px;top:702px;height:60px;border:2px solid #26262e;background:#15151b;text-align:center">
 <div class="l" style="font-size:13px;margin-top:3px">${l}</div>
 <div style="font:700 ${String(v).length > 10 ? 20 : 25}px/${String(v).length > 10 ? 1.55 : 1.25} Disp;color:${col}">${v}</div></div>`).join('')}
<div class="a" style="left:26px;top:766px;font:400 27px/1 Plex;color:#e8c968">${stars} <span style="font-size:19px">${c.rating.toFixed(1)}</span></div>
<div class="a" style="left:26px;top:796px;font:500 13px Plex;color:#9a958a">${c.trade}</div>
<div class="a" style="right:24px;top:768px">${barcode()}</div>
<div class="a" style="left:150px;top:520px;transform:rotate(-11deg);border:4px solid #ff2442;color:#ff2442;font:700 24px Disp;letter-spacing:.14em;padding:0 10px;background:rgba(10,10,12,.72)">BEGLAUBIGT</div>
</div></div>`;
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 600, height: 840 } });
  for (const [who, c] of Object.entries(CARDS)) {
    await page.setContent(html(c));
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: `sprites/${who}/ref/${who}_blackbox_id.png`, omitBackground: true });
  }
  await browser.close();
})();
