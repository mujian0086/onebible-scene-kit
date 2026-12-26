'use strict';
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const repo='https://github.com/mujian0086/onebible-scene-kit',release=repo+'/releases/download/';
const t={
browse:['素材库','Library'],vision:['我们的主张','Our vision'],contact:['反馈与合作','Get in touch'],title:['圣经影视素材库','Biblical scene library'],
intro:['从尼罗河畔到伯利恒，找到下一幕的场景和模型。','Find editable Blender locations and models for your next story, from the banks of the Nile to Bethlehem.'],
search:['搜索','Search'],hint:['搜索模型、地点、经文或编号','Model, place, passage or ID'],clear:['清除筛选','Clear filters'],
unity:['愿共同创作，成为教会彼此相遇的机会。','We hope that creating together can bring churches closer.'],
mission:['OneBible 希望为教会的合一尽一份力。无论是筹备中的读经软件，还是这里的影视素材库，我们都尽量采用中立的表达，让不同传统的使用者可以按自己的理解读经、研究和创作。','OneBible seeks to serve Christian unity. In both our planned Bible reader and this filmmaking library, we aim for a neutral presentation that leaves room for people to read, study and create within their own traditions.'],
position:['我们欢迎天主教、东正教、各新教传统及其他基督徒，也欢迎犹太社群和所有感兴趣的朋友使用这些资源。我们盼望各教会能在交流和合作中更了解彼此。','Catholics, Orthodox Christians, Protestants and Christians of every tradition are welcome here. We also warmly welcome Jewish communities and anyone interested in these resources. We hope churches will come to know one another better through conversation and collaboration.'],
invite:['我们目前从新教背景出发，难免有看不到的地方。如果某个译名、一件服饰或一处场景忽略了你的传统，欢迎告诉我们。我们会尽快了解情况、回应并作出必要的调整。想深入讨论某段经文的呈现，或与我们共同制作，欢迎在下方发起交流。','We come from a Protestant background and know we have blind spots. If a name, costume or scene overlooks your tradition, please tell us. We will review your feedback, respond and make needed changes as promptly as we can. We also welcome deeper conversations about a passage and proposals for collaboration.'],
public:['两个入口均为公开的 GitHub 留言，请勿填写私人联系方式。','Both links open public GitHub issues. Please leave out private contact details.'],
license:['原创素材 CC BY 4.0 · 工具 MIT','Original assets CC BY 4.0 · Tools MIT'],rights:['署名与来源 ↗','Credits & sources ↗'],feedback:['提出建议 ↗','Send feedback ↗'],collab:['讨论与合作 ↗','Discuss a project ↗'],
all:['全部','All'],scene:['场景','Scenes'],arch:['建筑','Architecture'],people:['人物','People'],prop:['道具','Props'],plant:['植被','Plants'],animal:['动物','Animals'],boat:['舟船','Boats'],nature:['地貌与环境','Landscape'],
any:['所有地点','All locations'],b:['伯利恒','Bethlehem'],e:['埃及','Egypt'],more:['继续浏览','Show more'],models:['模型集合','Collections'],empty:['没有匹配的素材，试试减少搜索条件。','No matches. Try fewer filters.'],copy:['复制集合名','Copy name'],done:['已复制','Copied'],share:['复制链接','Copy link'],close:['关闭','Close'],next:['下一件 →','Next →'],prev:['← 上一件','← Previous'],download:['下载源库','Download'],pack:['下载整包','Full pack'],help:['包含多件素材。用 Blender 5.3 选择「文件 → 追加 → 源库 → Collection」，搜索下方名称，勾选「集合实例」。','Contains multiple items. In Blender 5.3 use File → Append → library → Collection. Find the name below and enable Instance Collections.'],file:['完整解压 ZIP，保持 source 和 places 文件夹同级。打开下方文件。制作期剧照与公开版人物站位可能略有不同。','Extract the entire ZIP. Keep source and places together and open the file below. Production stills may differ slightly from the public poses.'],movie:['使用 Blender 5.3 打开整场工程，在时间轴跳到下方帧号，按小键盘 0 查看镜头。','Open the full scene in Blender 5.3, go to the frame below and press Numpad 0 for the camera.'],credit:['贡献者','Contributors'],thanks:['创作与发布 · OneBible','Direction and publication · OneBible'],ai:['AI 创作伙伴','AI collaborators'],team:['查看贡献记录 ↗','View contributions ↗'],variants:['同类变体','Similar items'],view:['浏览全部','Show all'],camera:['相机','Camera'],frame:['帧','Frame'],try:['下载','Download'],index:['浏览素材','Explore assets']};
const params=new URLSearchParams(location.search);
let lang=params.has('lang')?Number(params.get('lang')==='en'):Number(!navigator.language.toLowerCase().startsWith('zh'));
const tr=k=>t[k][lang],pick=(z,e)=>lang?e:z,loc=r=>tr(r.p?'e':'b');
const scenes=[
['nile','upriver','尼罗河上的远帆','Sail on the Nile',1,'01-City',12,128],
['lane','1105','伯利恒的石巷','A lane in Bethlehem',0,'',0,1105],
['town','yard1','丰年的河畔城镇','Town in plenty',1,'01-City',37,128],
['shelter','1660','马槽旁的灯火','The shelter',0,'',0,1660],
['grain','entry','粮仓庭院','Granary courtyard',1,'02-Harvest',1,125],
['field','1','牧羊人的野地','Shepherds’ field',0,'',0,1],
['gate','testgate','饥年开仓放粮','Grain distribution',1,'03-Distribution',2,52],
['port','boatA','河港舟船','Riverboat study',1,'04-Boats',1,1],
['famine','lean1','饥年的河湾','Town in famine',1,'06-Famine',37,54],
['crowd','actor1','河岸群演习作','People study',1,'05-People',1,1]
].map(([k,img,z,e,p,file,camera,frame])=>({k,img:'art/'+img+'.jpg',z,e,p,c:'scene',file:p?'places/'+file+'.blend':'The-Watch.blend',camera,frame}));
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
const passage=r=>r.p?pick('创世记 41:47–57','Genesis 41:47–57'):pick('路加福音 2:8–16','Luke 2:8–16');
const title=r=>pick(r.z,r.e),isScene=r=>r.c==='scene',size=r=>isScene(r)?(r.p?'1.13 GB':'695 MiB'):(files[r.lib].bytes/1048576).toFixed(1)+' MiB';
const url=r=>release+(isScene(r)?(r.p?'egypt-v0.1.0/Egypt-Genesis41.zip':'v0.2.0/The-Watch.blend'):'library-v1/'+r.lib);
const region=$('#region'),query=$('#query'),dlg=$('#detail');
let category=categories.includes(params.get('type'))?params.get('type'):'all',place=['0','1'].includes(params.get('place'))?params.get('place'):'',family='',shown=24,matches=[],current=null,hero=0;
query.value=params.get('q')||'';
function address(item=null){
 const u=new URL(location.href);u.search='';u.searchParams.set('lang',lang?'en':'zh');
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
 const words=[r.z,r.e,r.name,r.note,r.k,r.file,r.lib,r.p?'埃及 Egypt Genesis 创世记 41:47–57 GEN.41':'伯利恒 Bethlehem Luke 路加福音 2:8–16 LUK.2 圣诞 守夜 The Watch',...t[r.c],r.e==='Mary'?'玛利亚':'',r.c==='plant'?'vegetation':'',r.c==='animal'?'羊 sheep':''].join(' ').toLowerCase();
 return tokens.every(w=>words.includes(w))
 });
 const exact=matches.filter(r=>[r.k,r.z,r.e,r.name].some(n=>n&&n.toLowerCase()===query.value.trim().toLowerCase()));
 if(exact.length&&query.value.trim()&&!categories.some(c=>t[c].includes(query.value.trim())))matches=exact;
 $$('#tabs button').forEach(b=>{b.classList.toggle('on',b.dataset.cat===category);b.setAttribute('aria-pressed',b.dataset.cat===category)});
 $('#heading').textContent=family?tr('variants'):category==='all'?tr('index'):tr(category);
 $('#total').textContent=pick(matches.length+' 条记录',matches.length+' results');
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
 document.documentElement.lang=lang?'en':'zh-Hans';
 $$('[data-t]').forEach(n=>n.textContent=tr(n.dataset.t));
 $('#lang').textContent=pick('English','中文');$('#close').setAttribute('aria-label',tr('close'));
 query.placeholder=tr('hint');query.setAttribute('aria-label',tr('hint'));region.setAttribute('aria-label',tr('any'));
 $('#tabs').innerHTML=categories.map(c=>'<button data-cat="'+c+'">'+tr(c)+'</button>').join('');
 region.innerHTML=['any','b','e'].map((x,i)=>'<option value="'+(i===0?'':i-1)+'">'+tr(x)+'</option>').join('');region.value=place;
 for(const k of ['feedback','collab']){
  const headline=k==='feedback'?pick('素材与表达建议','Library feedback'):pick('交流与合作','Collaboration');
  const body=k==='feedback'?pick('相关素材或经文\n\n希望我们了解的背景与建议\n','Asset or passage\n\nContext and suggestions\n'):pick('希望深入讨论的主题或合作想法\n','Topic or collaboration proposal\n');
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
 let note=r.note&&!lang?r.note:'';
 if(r.k==='crowd')note=pick('制作期镜头，公开版为静态群演。','Production still. The public pack uses static figures.');
 if(r.c==='people'&&r.k.startsWith('PEO'))note=pick('静态群演，适合中远景。','Static figure for medium and wide shots.');
 if(r.k.startsWith('ACT'))note=pick('手部动作特写，建议按原机位取景。','Partial figures designed for close-ups of hands.');
 if(r.k==='LAN05')note=pick('空气体积，预览增强了密度以显示轮廓。','Atmosphere volume. Preview density increased for visibility.');
 if(r.k.startsWith('BN07'))note=pick('此源库已补入草叶透明贴图，原版整场包保持不变。','This library restores the grass alpha mask. The original scene pack is unchanged.');
 if(!r.p&&r.c==='people')note=pick('按影片机位制作，适合中远景，动作有限。','Designed for the film camera with limited motion. Best in wider views.');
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
$('#lang').onclick=()=>{lang=1-lang;setup()};
for(const link of $$('nav a'))link.onclick=()=>{for(const a of $$('nav a'))a.classList.toggle('active',a===link)};
const anchor=location.hash;
setup();
if(params.has('item'))show(all.find(r=>r.k===params.get('item')));
else if(['#library','#about','#contact','#contributors'].includes(anchor)){history.replaceState(null,'',location.href+anchor);document.getElementById(anchor.slice(1))?.scrollIntoView()}
else if(query.value||place||category!=='all')jump();
