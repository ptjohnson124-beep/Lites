/* the NEW forUnit matcher, tested standalone before it goes near the file */
function makeForUnit(cast){
 return (u) => {
  if (!u || !u.name) return null;
  const n = u.name.toLowerCase();
  const byLen = cast.slice().sort((a,b) => b.match.length - a.match.length);
  const word = (c) => {
   const i = n.indexOf(c.match); if (i < 0) return false;
   const b = i === 0 ? "" : n[i-1], a = n[i + c.match.length] || "";
   return !/[a-z0-9]/.test(b) && !/[a-z0-9]/.test(a);
  };
  return byLen.find(c => n === c.match) || byLen.find(word) ||
         byLen.find(c => n.indexOf(c.match) >= 0) || null;
 };
}
const cast=["dahlia","vergil","kevanna","cole","m.c.p.","mrs. namesin","mira"]
  .map(k=>({key:k,match:k}));
const f=makeForUnit(cast);
const units=["Dahlia Ishmael","Vergil","Kevanna","Cole Fairwind Vellusan","M.C.P.",
  "Mrs. Namesin","Mrs. Namesin (Mwelyn)","Mr. Namesin","Mr. Namesin (Gadara)",
  "Mira","Amirah Volkesh","Mirash Kelvar","Choir Husk — Mira, Verdant Echo",
  "MIRA — PRIME DISTORTION","MIRA — PRIME","Iss","Nisal Zethra","Generic Merc"];
const old=(u)=>cast.find(c=>u.toLowerCase().indexOf(c.match)>=0)||null;
console.log("unit".padEnd(34),"OLD".padEnd(14),"NEW");
for(const u of units){
  const o=old(u), n=f({name:u});
  const mark = (o&&o.key)!==(n&&n.key) ? "   <= CHANGED" : "";
  console.log(u.padEnd(34),String(o&&o.key).padEnd(14),String(n&&n.key)+mark);
}
