// Run in the x.com tab after XCD===1. Set window.MAX to the newest status id already in xposts_raw.json first.
(()=>{const MAX=window.MAX;const gt=(a,b)=>a.length!=b.length?a.length>b.length:a>b;
const XC=JSON.parse(localStorage.xc||'{}'),IA=JSON.parse(localStorage.xia||'{}');
const bad=/^More Details|Most games with|in NBA history|You Need to Know$|birthday|timeline:$/i;
const res={};
const add=(id,r,full,sur)=>{const m=r[2].match(/^\/([^/]+)\/status\/(\d+)/);if(!m||!gt(m[2],MAX))return;
 let L=r[1].split('\n').map(s=>s.trim()).filter(Boolean);
 if(L.length>2&&/^(Injur|Update|Report)/i.test(L[0]))L=[L[0],...L.slice(1).filter(s=>s.toLowerCase().includes(full.toLowerCase())||s.toLowerCase().startsWith(sur.toLowerCase()))];
 let t=L.join(' / ').replace(/( \/ (#\w+ ?)+)+$/,'').replace(/ \/ Via \/ @\w+$/,'');
 if(bad.test(t)||/ -$/.test(t)||!t)return;if(t.length>170)t=t.slice(0,169)+'…';
 (res[id]=res[id]||[]).push([r[0].slice(5),m[1],t,m[2]]);};
for(const [id,n,tm] of CP){const full=n.replace(/ (Jr\.|III|II|IV)$/,'');const sur=full.split(' ').slice(1).join(' ')||full;
 (XC[id]||[]).forEach(r=>add(id,r,full,sur));
 (IA[tm]||[]).filter(r=>r[1].toLowerCase().includes(full.toLowerCase())).forEach(r=>add(id,r,full,sur));}
for(const k in res){const seen=new Set();res[k]=res[k].filter(x=>!seen.has(x[3])&&seen.add(x[3])).sort((a,b)=>gt(a[3],b[3])?-1:1).slice(0,3);}
const s=JSON.stringify(res);window.XOUT=[];for(let i=0;i<s.length;i+=950)window.XOUT.push(s.slice(i,i+950));
return [Object.keys(res).length,Object.values(res).flat().length,XOUT.length];})()
