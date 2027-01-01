// The lieutenants' matched scope-blade, as a reference picture for the prompts.
// Run from the repo root:  node sprites/lieutenants/ref/blade_guide.js
const { chromium } = require('playwright');
const ink = '#15121a', blue = '#1f5fd0', gold = '#d9ab45';
const spine = 'M470 252 C800 240 1180 215 1530 168';
const edge = 'C1500 235 1440 268 1360 284 C1100 322 760 330 470 322';
// engraved line: jagged at the guard, dead flat toward the tip
let wave = '';
for (let x = 500; x <= 1420; x += 7) {
  const amp = 26 * Math.max(0, 1 - (x - 500) / 460) ** 1.4;
  const mid = 287 - 66 * ((x - 470) / 1060) ** 2;
  wave += (wave ? 'L' : 'M') + x + ' ' + (mid + (Math.round(x / 7) % 2 ? amp : -amp)).toFixed(1);
}
let wrap = '';
for (let x = 82; x < 410; x += 44)
  wrap += `<path d="M${x} 287 l22 -27 l22 27 l-22 27 z" fill="#b9b6c2" stroke="${ink}" stroke-width="4"/>`;
const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="500">
<rect width="1600" height="500" fill="#fff"/>
<g stroke="${ink}" stroke-width="6" stroke-linejoin="round">
 <path d="M60 254 h370 v66 h-370 q-22 -33 0 -66 z" fill="#4a4652"/>
 <path d="M412 322 q-4 50 -40 58 q18 -20 14 -58" fill="${blue}"/>
 <ellipse cx="443" cy="287" rx="17" ry="66" fill="#26222c"/>
 <path d="${spine} ${edge} Z" fill="#dfe4ee"/>
 <rect x="462" y="250" width="46" height="74" fill="${gold}"/>
</g>
${wrap}
<path d="M475 284 q10 12 20 0 M478 292 l-3 8 M485 295 v9 M492 292 l3 8" fill="none" stroke="${ink}" stroke-width="3.5"/>
<path d="M515 306 C760 312 1100 302 1350 266 C1410 255 1455 235 1485 208" fill="none" stroke="#fff" stroke-width="9"/>
<path d="${wave}" fill="none" stroke="${blue}" stroke-width="6"/>
<!-- the bore: a small muzzle where the spine meets the point -->
<ellipse cx="1507" cy="183" rx="8" ry="12" transform="rotate(62 1507 183)" fill="#050406" stroke="${ink}" stroke-width="4"/>
<!-- the scope hovers above the spine, with nothing holding it -->
<g stroke="${ink}" stroke-width="6" stroke-linejoin="round">
 <path d="M540 150 h50 l14 10 h150 l24 -22 h52 v88 h-52 l-24 -22 h-150 l-14 10 h-50 z" fill="#2b2833"/>
 <rect x="640" y="146" width="44" height="16" fill="${blue}"/>
 <ellipse cx="830" cy="182" rx="13" ry="44" fill="#6fd0ff"/>
</g>
</svg>`;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 500 } });
  await p.setContent('<body style="margin:0">' + svg);
  await p.screenshot({ path: 'sprites/lieutenants/ref/blade_guide.png' });
  await b.close();
})();
