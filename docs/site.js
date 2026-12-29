'use strict';
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const repo='https://github.com/mujian0086/onebible-scene-kit',release=repo+'/releases/download/';
const t={
  "browse": "Library",
  "vision": "Our vision",
  "contact": "Get in touch",
  "title": "Biblical scene library",
  "intro": "Find editable Blender locations and models for your next story, from the banks of the Nile to Bethlehem.",
  "search": "Search",
  "hint": "Model, place, passage or ID",
  "clear": "Clear filters",
  "unity": "We hope that creating together can bring churches closer.",
  "mission": "OneBible seeks to serve Christian unity. In both our Bible reader and this filmmaking library, we aim for a neutral presentation that leaves room for people to read, study and create within their own traditions.",
  "position": "Catholics, Orthodox Christians, Protestants and Christians of every tradition are welcome here. We also warmly welcome Jewish communities and anyone interested in these resources. We hope churches will come to know one another better through conversation and collaboration.",
  "invite": "We come from a Protestant background and know we have blind spots. If a name, costume or scene overlooks your tradition, please tell us. We will review your feedback, respond and make needed changes as promptly as we can. We also welcome deeper conversations about a passage and proposals for collaboration.",
  "public": "Both links open public GitHub issues. Please leave out private contact details.",
  "license": "Original assets CC BY 4.0 · Tools MIT",
  "rights": "Credits & sources ↗",
  "feedback": "Send feedback ↗",
  "collab": "Discuss a project ↗",
  "all": "All",
  "scene": "Scenes",
  "arch": "Architecture",
  "people": "People",
  "prop": "Props",
  "plant": "Plants",
  "animal": "Animals",
  "boat": "Boats",
  "nature": "Landscape",
  "any": "All locations",
  "b": "Bethlehem",
  "e": "Egypt",
  "more": "Show more",
  "models": "Collections",
  "empty": "No matches. Try fewer filters.",
  "copy": "Copy ID or name",
  "done": "Copied",
  "share": "Copy link",
  "close": "Close",
  "next": "Next →",
  "prev": "← Previous",
  "download": "Download",
  "pack": "Full pack",
  "help": "In Blender 5.3 choose File → Append → library → Collection. Search for the ID prefix or name below and enable Instance Collections.",
  "file": "Extract the entire ZIP. Keep source and places together and open the file below. Production stills may differ slightly from the public poses.",
  "movie": "Open the full scene in Blender 5.3, go to the frame below and press Numpad 0 for the camera.",
  "credit": "Contributors",
  "thanks": "Direction and publication · OneBible",
  "ai": "AI collaborators",
  "team": "View contributions ↗",
  "variants": "Similar items",
  "view": "Show all",
  "camera": "Camera",
  "frame": "Frame",
  "try": "Download",
  "index": "Explore assets"
};
const params=new URLSearchParams(location.search);
const tr=k=>t[k],loc=r=>tr(r.p?'e':'b');
const scenes=[
['nile','upriver','Sail on the Nile',1,'01-City',12,128],
['lane','1105','A lane in Bethlehem',0,'',0,1105],
['town','yard1','Town in plenty',1,'01-City',37,128],
['shelter','1660','The shelter',0,'',0,1660],
['grain','entry','Granary courtyard',1,'02-Harvest',1,125],
['field','1','Shepherds’ field',0,'',0,1],
['gate','testgate','Grain distribution',1,'03-Distribution',2,52],
['port','boatA','Riverboat study',1,'04-Boats',1,1],
['famine','lean1','Town in famine',1,'06-Famine',37,54],
['crowd','actor1','People study',1,'05-People',1,1]
].map(([k,img,e,p,file,camera,frame])=>({k,img:'art/'+img+'.jpg',e,p,c:'scene',file:p?'places/'+file+'.blend':'The-Watch.blend',camera,frame}));
const first=['BOAT01','HME01','PEO01','PAL01','Oil lamp 02','Sheep 01','Mary','BAK07','ADM02','SLO03','FIG01','BN0101','Limestone feed trough 01','QUA04','HME07','PEO04','RB07','Street facade 01','NAV03','JAR02','REED02','TRE01','BAK06','Swaddled baby','Joseph','Hand laid yard wall 01','BOAT02','PEO08','Clay jar 01'];
const order=r=>{let i=first.indexOf(r.p?r.k:r.name);return i===-1?999:i};
const families=new Map();
for(const r of models){
 r.img='art/models/'+r.k+'.jpg';
 r.group=r.p?r.k.replace(/\d\d$/,''):r.name.replace(/ \d+$/,'');
 if(['BAK','ACT','ADM','ARC','QUA','LAN','NIL','RB','YRD','GRA','NAV','TLS','INK'].includes(r.group))r.group=r.k;
 r.group=r.p+'-'+r.c+'-'+r.group;
 if(!families.has(r.group))families.set(r.group,[]);
 families.get(r.group).push(r);
}
const sorted=models.slice().sort((a,b)=>order(a)-order(b));
const lead=[],rest=[],seen=new Set();
for(const r of sorted){(seen.has(r.group)?rest:lead).push(r);seen.add(r.group)}
const all=[scenes[2],scenes[1],...lead.slice(0,6),scenes[0],scenes[3],...lead.slice(6,20),...scenes.slice(4),...lead.slice(20),...rest];
const categories=['all','scene','arch','people','prop','plant','animal','boat','nature'];
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const icon='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"/></svg>';
const passage=r=>r.p?'Genesis 41:47–57':'Luke 2:8–16';
const title=r=>r.e,isScene=r=>r.c==='scene',size=r=>isScene(r)?(r.p?'1.12 GB':'695 MiB'):(files[r.lib].bytes/1048576).toFixed(1)+' MiB';
const url=r=>release+(isScene(r)?(r.p?'egypt-v0.1.0/Egypt-Genesis41.zip':'v0.2.0/The-Watch.blend'):'library-v1/'+r.lib);
const region=$('#region'),query=$('#query'),dlg=$('#detail');
let category=categories.includes(params.get('type'))?params.get('type'):'all',place=['0','1'].includes(params.get('place'))?params.get('place'):'',family='',shown=24,matches=[],current=null,hero=0;
query.value=params.get('q')||'';
function address(item=null){
 const u=new URL(location.href);u.search='';
 if(category!=='all')u.searchParams.set('type',category);
 if(place)u.searchParams.set('place',place);
 if(query.value)u.searchParams.set('q',query.value);
 if(item)u.searchParams.set('item',item.k);
 u.hash='';return u.href
}
function sync(){try{history.replaceState(null,'',address(current))}catch{}}
function drawHero(){
 const r=scenes[hero];$('#hero').style.setProperty('--image','url("'+r.img+'")');$('#story').textContent=title(r)+'　↗';
 $('#switch').innerHTML=scenes.slice(0,4).map((a,i)=>'<button aria-label="'+title(a)+'" data-slide="'+i+'" class="'+(i===hero?'on':'')+'"><span></span></button>').join('')
}
function render(){
 const tokens=query.value.toLowerCase().trim().split(/\s+/);
 matches=all.filter(r=>{
 if(family&&family!==r.group||place!==''&&place!==String(r.p)||category!=='all'&&category!==r.c)return false;
 const words=[r.e,r.name,r.note,r.k,r.file,r.lib,r.p?'Egypt Genesis 41:47–57 GEN.41':'Bethlehem Luke 2:8–16 LUK.2 Christmas The Watch',t[r.c],r.c==='plant'?'vegetation':'',r.c==='animal'?'sheep':''].join(' ').toLowerCase();
 return tokens.every(w=>words.includes(w))
 });
 const exact=matches.filter(r=>[r.k,r.e,r.name].some(n=>n&&n.toLowerCase()===query.value.trim().toLowerCase()));
 if(exact.length&&query.value.trim()&&!categories.some(c=>t[c].toLowerCase()===query.value.trim().toLowerCase()))matches=exact;
 $$('#tabs button').forEach(b=>{b.classList.toggle('on',b.dataset.cat===category);b.setAttribute('aria-pressed',b.dataset.cat===category)});
 $('#heading').textContent=family?tr('variants'):category==='all'?tr('index'):tr(category);
 $('#total').textContent=matches.length+(matches.length===1?' result':' results');
 $('#reset').hidden=!family&&!query.value&&!place&&category==='all';
 $('#grid').innerHTML=matches.slice(0,shown).map(r=>{
 const hint=esc((isScene(r)?tr('pack'):tr('download'))+' · '+(r.lib||r.file)+' · '+size(r));
 return '<article class="card"><button class="open" data-id="'+r.k+'"><span class="pic" style="display:block"><img loading="lazy" width="560" height="420" src="'+r.img+'" alt=""><span class="chip">'+tr(r.c)+'</span></span><span class="caption"><b>'+esc(title(r))+'</b><small>'+loc(r)+' · '+(r.p&&!isScene(r)?r.k:passage(r))+'</small></span></button><a class="down" aria-label="'+hint+'" title="'+hint+'" href="'+url(r)+'">'+icon+'</a></article>'
 }).join('');
 $('#more').innerHTML=!matches.length?tr('empty'):matches.length>shown?'<button id="load">'+tr('more')+' ↓</button><span>'+shown+' / '+matches.length+'</span>':'';
 sync()
}
function update(){shown=24;family='';render()}
function reset(){category='all';place=region.value=query.value='';update()}
function jump(){$('#library').scrollIntoView({block:'start'})}
function setup(){
 
 $$('[data-t]').forEach(n=>n.textContent=tr(n.dataset.t));
 $('#close').setAttribute('aria-label',tr('close'));
 query.placeholder=tr('hint');query.setAttribute('aria-label',tr('hint'));region.setAttribute('aria-label',tr('any'));
 $('#tabs').innerHTML=categories.map(c=>'<button data-cat="'+c+'">'+tr(c)+'</button>').join('');
 region.innerHTML=['any','b','e'].map((x,i)=>'<option value="'+(i===0?'':i-1)+'">'+tr(x)+'</option>').join('');region.value=place;
 for(const k of ['feedback','collab']){
  const headline=k==='feedback'?'Library feedback':'Collaboration';
  const body=k==='feedback'?'Asset or passage\n\nContext and suggestions\n':'Topic or collaboration proposal\n';
  $('#'+k).href=repo+'/issues/new?title='+encodeURIComponent('['+headline+'] ')+'&body='+encodeURIComponent(body)
 }
 drawHero();render()
}
async function copy(btn,value){
 try{await navigator.clipboard.writeText(value);let before=btn.textContent;btn.textContent=tr('done');setTimeout(()=>btn.textContent=before,1600)}catch{prompt(tr('copy'),value)}
}
function show(r){
 if(!r)return;current=r;sync();const scene=isScene(r),v=families.get(r.group)||[];
 let label=scene?r.file+' · '+(r.p?tr('camera')+' '+String(r.camera).padStart(2,'0')+' · ':'')+tr('frame')+' '+r.frame:r.name;
 let note=r.note||'';
 if(r.k==='crowd')note='Production still. The public pack uses static figures.';
 if(r.c==='people'&&r.k.startsWith('PEO'))note='Static figure for medium and wide shots.';
 if(r.k.startsWith('ACT'))note='Partial figures designed for close-ups of hands.';
 if(r.k==='LAN05')note='Atmosphere volume. Preview density increased for visibility.';
 if(r.k.startsWith('BN07'))note='This library restores the grass alpha mask. The scene pack retains the original models.';
 if(!r.p&&r.c==='people')note='Designed for the film camera with limited motion. Best in wider views.';
 const source=repo+'/blob/main/'+(r.p?'egypt/':'')+'RIGHTS.md';
 $('#panel').innerHTML='<div class="visual"><img alt="'+esc(title(r))+'" src="'+r.img+'"></div><div class="info"><small>'+loc(r)+'　/　'+tr(r.c)+'</small><h2 id="itemTitle">'+esc(title(r))+'</h2><small>'+passage(r)+' · Blender 5.3</small>'+(note?'<p>'+esc(note)+'</p>':'')+'<p>'+tr(scene?(r.p?'file':'movie'):'help')+'</p><code>'+esc((scene?'':r.lib+'\n')+label)+'</code><div class="actions"><a class="solid" href="'+url(r)+'">'+icon+tr(scene?'pack':'download')+' · '+size(r)+'</a>'+(!scene?'<button id="copy" class="light">'+tr('copy')+'</button>':'')+'</div><small>OneBible · CC BY 4.0　<a href="'+source+'">'+tr('rights')+'</a></small><div class="controls"><button id="share">'+tr('share')+'</button>'+(v.length>1?'<button id="variants">'+tr('variants')+' ('+v.length+')</button>':'')+'<button id="next">'+tr('next')+'</button></div></div>';
 if(!scene)$('#copy').onclick=e=>copy(e.target,r.name);
 $('#share').onclick=e=>copy(e.target,address(r));
 if(v.length>1)$('#variants').onclick=()=>{dlg.close();category=r.c;query.value='';place=region.value=String(r.p);family=r.group;shown=24;render();jump()};
 $('#next').hidden=matches.length===1&&matches.includes(r);$('#next').onclick=()=>step(1);if(!dlg.open)dlg.showModal();dlg.scrollTop=0
}
function step(i){const list=matches.includes(current)?matches:all;show(list[(list.indexOf(current)+i+list.length)%list.length])}
$('#tabs').onclick=e=>{if(e.target.dataset.cat){category=e.target.dataset.cat;update()}};
region.onchange=()=>{place=region.value;update()};
query.oninput=update;$('#form').onsubmit=e=>{e.preventDefault();update();jump()};
$('#reset').onclick=reset;
$('#grid').onclick=e=>{const a=e.target.closest('[data-id]');if(a)show(all.find(r=>r.k===a.dataset.id))};
$('#more').onclick=e=>{if(e.target.id==='load'){shown+=32;render()}};
$('#switch').onclick=e=>{let a=e.target.closest('[data-slide]');if(a){hero=Number(a.dataset.slide);drawHero()}};
$('#story').onclick=()=>show(scenes[hero]);$('#close').onclick=()=>dlg.close();dlg.onclick=e=>{if(e.target===dlg)dlg.close()};dlg.onclose=()=>{current=null;sync()};
dlg.onkeydown=e=>{if(e.key==='ArrowRight')step(1);if(e.key==='ArrowLeft')step(-1)};

for(const link of $$('nav a'))link.onclick=()=>{for(const a of $$('nav a'))a.classList.toggle('active',a===link)};
const anchor=location.hash;
setup();
if(params.has('item'))show(all.find(r=>r.k===params.get('item')));
else if(['#library','#about','#contact','#contributors'].includes(anchor)){history.replaceState(null,'',location.href+anchor);document.getElementById(anchor.slice(1))?.scrollIntoView()}
else if(query.value||place||category!=='all')jump();
