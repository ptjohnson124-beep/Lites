const names=require("./allnames.json");
const cast=["dahlia","vergil","kevanna","cole","m.c.p.","mrs. namesin","mira"].map(k=>({key:k,match:k}));
const byLen=cast.slice().sort((a,b)=>b.match.length-a.match.length);
const word=(n,c)=>{const i=n.indexOf(c.match);if(i<0)return false;
  const b=i===0?"":n[i-1],a=n[i+c.match.length]||"";
  return !/[a-z0-9]/.test(b)&&!/[a-z0-9]/.test(a);};
const OLD=u=>cast.find(c=>u.toLowerCase().indexOf(c.match)>=0)||null;
const NEW=u=>{const n=u.toLowerCase();
  return byLen.find(c=>n===c.match)||byLen.find(c=>word(n,c))||null;};  // NO substring tier
let changed=[],lost=[];
for(const u of names){
  const o=OLD(u),x=NEW(u);
  if((o&&o.key)!==(x&&x.key)) changed.push([u,o&&o.key,x&&x.key]);
  if(o&&!x) lost.push([u,o.key]);
}
console.log("total names scanned:",names.length);
console.log("\nmatches that CHANGE (old -> new):");
for(const [u,o,x] of changed) console.log("  "+u.padEnd(42)+String(o).padEnd(14)+"-> "+x);
