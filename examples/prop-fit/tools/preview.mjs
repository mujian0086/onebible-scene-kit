// Regenerate from the redistributable GLBs. Output is self-contained, script-free HTML.
import {readFileSync,writeFileSync} from 'node:fs'
import {demo} from '../check.mjs'
import {readMesh} from '../mesh.mjs'
const rows=demo()
const at=(id,i)=>rows.find(r=>r.id===id).levels[i]
const fmt=n=>Number(n).toFixed(2)
const n=x=>+x.toFixed(1)
function wall(i){
 const lod=i?'far':'near'
 const bytes=readFileSync(new URL('../models/'+lod+'.glb',import.meta.url))
 const item=at('wall',i)
 const a=readMesh(bytes,'WallBaseA'),b=readMesh(bytes,'WallBaseB')
 const face=(mesh,scale,ink)=>{
   const {points,indices}=mesh
   const d=[]
   for(let j=0;j<indices.length;j+=3){
     const tri=[0,1,2].map(k=>points[indices[j+k]])
     const [u,v,w]=tri
     if ((v.x-u.x)*(w.y-u.y)-(v.y-u.y)*(w.x-u.x)<=0) continue
     d.push('M'+tri.map(p=>n(432+scale*335*p.x)+','+n(330-scale*335*p.y)).join('L')+'Z')
   }
   return '<path fill="'+ink+'" stroke="#ffffff" stroke-opacity=".36" stroke-width=".65" d="'+d.join('')+'"/>'
 }
 const old=n(330-a.box.max.y*335),top=n(330-b.box.max.y*335*item.scale)
 return `<section class="lod ${lod}">
 <div class="kpis"><div><small>Ground drift</small><b>${fmt(item.baseMm)} <em>mm</em></b></div>
 <div><small>Top drift</small><b class="rust">+${fmt(item.topMm)} <em>mm</em></b></div>
 <div><small>Detail loss</small><b>${fmt(at('wall-detail',i).contactMm)} <em>mm</em></b></div></div>
 <svg viewBox="0 0 960 375" role="img" aria-label="Replacement wall against the previous top and ground planes">
 <text x="54" y="33">WALL B　/　${lod.toUpperCase()}　 ·　${item.triangles[1]} TRIANGLES</text>
 ${face(b,item.scale,'#797674')}
 <path d="M44 330H910" stroke="#161514" stroke-width="2"/>
 <path d="M44 ${old}H842" stroke="#161514" stroke-dasharray="7 5" stroke-width="2"/>
 <path d="M44 ${top}H858" stroke="#b33e1c" stroke-width="2.5"/>
 <path d="M836 ${top}V${old}M828 ${old}H844M828 ${top}H844" stroke="#b33e1c" stroke-width="2"/>
 <text x="849" y="${top-13}" fill="#b33e1c">B</text><text x="849" y="${old+24}">A</text>
 <text x="54" y="357">Y = 0　·　SHARED BASE</text></svg>
 <p>A → B　${item.triangles.join(' → ')} triangles　·　uniform scale ×${item.scale}　·　limit 10 mm</p></section>`
}
const body=`<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'">
<title>Prop Fit · Wall replacement check</title><style>
:root{
 --paper:#fff;--ink:#161514;--sub:#57534e;--dim:#96918a;--well:#f6f5f2;--over:#f3f2ee;--rule:#eceae5;--edge:#dbd8d1;
 --ui:"Segoe UI Variable Text","Segoe UI",system-ui,sans-serif;--mono:"Cascadia Mono",ui-monospace,monospace;
 --card:0 0 0 1px rgb(22 21 20 / 5%),0 1px 3px rgb(22 21 20 / 6%),0 6px 16px rgb(22 21 20 / 5%);
 --sm:10px;--md:14px;--lg:20px;--pill:999px
}
:focus-visible{outline:2px solid currentColor;outline-offset:3px}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}

*{box-sizing:border-box}body{background:#ffffff;color:#161514;margin:0;font:15px/1.6 var(--ui)}
main{max-width:1040px;margin:auto;padding:5vw 5vw 45px}header{display:flex;justify-content:space-between;gap:16px;border-bottom:2px solid;padding-bottom:12px;letter-spacing:.1em;font-size:12px}
h1{font:650 clamp(32px,5vw,58px)/1.2 var(--ui);letter-spacing:-.035em;margin:35px 0 12px}
p{color:#57534e;max-width:80ch;margin:8px 0 22px}.rust{color:#aa381b}
input{position:absolute;opacity:0}label{display:inline-block;padding:8px 21px;border:1px solid #161514;cursor:pointer;margin-bottom:16px}
input:checked+label{background:#161514;color:white}input:focus-visible+label{outline:3px solid #161514}
#far:checked~.near,#near:checked~.far{display:none}.kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.kpis>div{border-top:1px solid #dbd8d1;padding-top:10px}b{display:block;font-size:clamp(19px,4vw,36px);font-variant-numeric:tabular-nums}em,small{font:normal 13px system-ui}
svg{display:block;width:100%;background:#f6f5f2;margin-top:16px;font:16px monospace}
table{border-collapse:collapse;width:100%;text-align:right;font:15px/1.5 monospace}td,th{padding:10px 0;border-bottom:1px solid #eceae5}td:first-child,th:first-child{text-align:left}small{color:#57534e}footer{margin-top:35px;font-size:13px}a{color:inherit}
@media(max-width:540px){h1{font-size:clamp(20px,6.95vw,31px)}small,em,table{font-size:11px}p{font-size:14px}header{font-size:10px}.kpis small{display:block;min-height:32px}}
input,select,img,svg{border-radius:var(--sm)}label{border-radius:var(--pill)}a{text-underline-offset:4px}h1{letter-spacing:-.035em}
label{font:600 13px/1.5 var(--ui)}
</style><main>
<header><strong>ONEBIBLE　/　SCENE KIT</strong><span>PROP FIT　·　01</span></header>
<h1>Same ground line. How far does the top move?</h1>
<p>Wall B is scaled uniformly to fit the footprint of wall A. Their base centers coincide. The dashed line marks the top of A and the red line marks the top of B. Switch levels of detail to compare top drift and contact loss.</p>
<input type="radio" id="near" name="lod" checked><label for="near">Near</label>
<input type="radio" id="far" name="lod"><label for="far">Far</label>
${wall(0)}${wall(1)}
<h2>Results in millimeters</h2>
<p>For swaps, compare the top heights. The floating case also checks ground drift. Contact cases measure the distance to the nearest triangle. The two wall contacts are measured separately at different points on A.</p>
<table><thead><tr><th>Case</th><th>Near</th><th>Far</th><th>Result</th></tr></thead><tbody>
${rows.map(r=>'<tr><td>'+r.id+'</td>'+r.levels.map(l=>'<td>'+fmt(l.contactMm??l.topMm)+'</td>').join('')+'<td class="'+(r.pass?'':'rust')+'">'+(r.pass?'PASS':[...new Set(r.levels.flatMap(l=>l.reasons))].join('+'))+'</td></tr>').join('')}
</tbody></table>
<p>Review any contact gap over 1 mm, ground drift over 0.1 mm or top drift over 10 mm. The tests include deliberate failures. The front projection shows the scale of the change.</p>
<footer>Adapted from <a href="https://github.com/mujian0086/onebible-scene-kit">OneBible Scene Kit</a> · Stone-study · CC BY 4.0 · Geometry simplified and reprojected. See RIGHTS.md.</footer></main></html>`
writeFileSync(new URL('../preview.html',import.meta.url),body+'\n')
