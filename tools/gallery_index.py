"""Build docs/data.js and copy original Blender proof images. Standard library only."""
import csv,json,hashlib,re,shutil,sys
from pathlib import Path as P
root=P(__file__).resolve().parents[1]
stage=P(sys.argv[1])
out=root/'docs/art/models'
out.mkdir(exist_ok=True,parents=True)
packs={n:p for p,ns in json.loads((root/'catalog/watch-packs.json').read_bytes()).items() for n in ns}
files=json.loads((root/'catalog/gallery-files.json').read_bytes())
samples=('bark','dry','grass','shrub','stones','boulder')
en={}
def names(prefix,s):
 for i,t in enumerate(s.split('|'),1):en[prefix+('%02d'%i)]=t
names('BAK','Worn workbench|Woven table cloth|Sheaf of grain|Basket of grain|Scattered wheat|Fired clay oven|Saddle quern|Mortar and pestle|Bakery courtyard|Winnowing sieve')
names('ADM','Columned hall|North colonnade|Court gatehouse|Enclosure wall|Garden pool')
names('ACT','Filling the silo · hands|Counting grain · hands|Measuring grain · hands')
names('ARC','Mudbrick steps|Silo platform|Palm canopy|Linen awning|Gate and bench|Courtyard wall|Covered store|Earth wall|Gate lever')
names('FUR','Ledger desk')
names('GRA','Stored grain|Falling grain')
names('INK','Writing board|Reed pens and ink')
names('LAN','Packed earth|Valley cliffs|Town rooftops|Town lanes|Dust volume|Yard details')
names('SLO','Old round silo|High silo|Open silo|Plastered silo|South silo|Deep silo|Plain silo|Grain chute|Gate and rope')
names('TLS','Bound ladder|Reed basket')
names('TRE','Date palm · full|Date palm · sparse')
names('NIL','East bank|West bank|Distant ridges|Ripples and wakes|South gangway|North gangway|Fields of plenty|Fallow fields')
names('FIG','Courtyard fig tree|Fig grove')
names('PAL','Fruiting date palm|Leaning date palm|Date palm 03|Date palm 04|Date palm 05')
names('REED','Papyrus|Reeds|Short grass')
names('RB','Rock ledge|River stones|Deadwood|Bank grass A|Bank grass B|Palm basket|Woven basket|Wood bowl A|Wood bowl B|Earthenware')
names('HME','Stone doorstep|Shaded porch|Half-open door|Rooftop jars|Court pavilion|Mudbrick home|Drying terrace|Weaver’s house|Two-storey home|Narrow lane|Workshop|Old plaster|House and store|Riverfront home')
names('PEO','Basket carrier|Grain porter|Scooping grain|Scribe|Stern oarsman|In conversation|Measure in hand|Passerby|Carrying a sack|Two baskets|Market exchange|Dock worker|Looking ashore|Bagging grain|Boatman|Walking to the yard')
names('QUA','Quay wall|River stairs|Long jetty|Short jetty|Bound jars|Reed bundle|Fishing net|Shaded table|Grain sacks|Water shelter')
names('BOAT','Canopied boat|Ochre sailboat|Furled sailboat|Lowered mast|Open cargo boat')
names('NAV','Long hull|Merchant hull|Linen sail|Ochre sail|Furled sail|Deck canopy|Jars and sacks|Foredeck supplies')
names('YRD','Small granary|Mudbrick making|Bread oven|Drying mats|Grain store|Potter’s yard|Straight wall|Rear wall|Low wall|Three silos|North courtyard|Walled courtyard|Drying yard|Haystack|Bowl and grain|Packed baskets')
bank='Cliff|Outcrop|Boulder|Pebbles|Rocks|Dry branches|Bank grass|Gravel|Shrub|Flowers|Wild plants'.split('|')
def info(r):
 n=r['collection']
 if r['id'].startswith('beth'):
  k='W'+hashlib.sha1(n.encode()).hexdigest()[:9]
  stem=re.sub(r' \d+$','',n)
  title=n;cat='prop'
  if n.startswith('Sample'):
   kind=next(t for t in samples if t in n)
   title=n[7:].replace('namaqualand_','').replace('_LOD0','').replace('_',' ').capitalize()
   cat='nature' if kind in ('stones','boulder') else 'plant'
  elif stem in ('Mary','Joseph','Swaddled baby'):cat='people'
  elif stem=='Sheep':cat='animal'
  elif n.startswith(('Street','Hewn','Weathered','Hand laid','Threshold','Lane')):cat='arch'
  return k,title,cat,packs[n]
 k=n;lib=P(r['library']).name
 title=en.get(k);cat='prop'
 if k.startswith('BN'):
  i=int(k[2:4]);title=bank[i-1]+' '+k[4:]
  cat='plant' if i in (6,7,9,10,11) else 'nature'
 elif k.startswith(('JAR','BAG','DST')):title={'JAR':'Clay jar','BAG':'Grain sack','DST':'Distant street'}[k[:3]]+' '+k[3:]
 if k.startswith(('PEO','ACT')):cat='people'
 elif k.startswith(('NAV','BOAT')):cat='boat'
 elif k.startswith(('PAL','FIG','TRE','REED')) or k in ['RB03','RB04','RB05','BAK03']:cat='plant'
 elif k in 'RB01 RB02 LAN01 LAN02 LAN05 NIL01 NIL02 NIL03 NIL04 NIL07 NIL08'.split():cat='nature'
 elif k.startswith(('ADM','ARC','HME','DST','SLO')) or k in 'BAK09 YRD01 YRD05 YRD07 YRD08 YRD09 YRD10 YRD11 YRD12 LAN03 LAN04 QUA01 QUA02 QUA03 QUA04 QUA08 QUA10 NIL05 NIL06'.split():cat='arch'
 return k,title,cat,lib
rows=[];missing=[]
for r in csv.DictReader((root/'catalog/library.csv').open(encoding='utf8')):
 k,title,cat,lib=info(r)
 assert title and lib in files,(k,title)
 src=next((stage/sub/(k+'.jpg') for sub in ('revised','corrected','stills') if (stage/sub/(k+'.json')).exists()),None)
 if not src:missing.append(k);continue
 meta=json.loads(src.with_suffix('.json').read_bytes())
 assert meta['name']==r['collection'] or (r['id'].startswith('egypt-') and meta['name'].split()[0]==k)
 shutil.copyfile(src,out/src.name)
 rows.append(dict(k=k,e=title,c=cat,p=int(not k.startswith('W')),name=r['collection'],lib=lib,note=r['notes'].split('. ',1)[-1],frame=meta['frame']))
print(len(rows),'models',len(missing),'missing',missing[:7])
assert len(set(r['k']for r in rows))==len(rows)
if missing and '--partial' not in sys.argv: raise ValueError('Incomplete preview set')
(root/'docs/data.js').write_bytes(('const files='+json.dumps(files)+';\nconst models='+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+';\n').encode())
