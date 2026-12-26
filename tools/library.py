"""Build the cross-project index or find a Blender collection. Python 3.9+, standard library."""
from pathlib import Path
import csv, io, argparse, json
from urllib.parse import quote
from html import escape

ROOT = Path(__file__).resolve().parents[1]
WATCH = {'Clay jar':'陶罐','Draped':'麻布','Hand laid':'石墙','Hanging':'挂布','Hewn':'门柱',
         'Joseph':'约瑟 人物','Ladder':'梯子','Lane':'小巷 路面','Lidded':'带盖篮子','Limestone':'马槽',
         'Mary':'马利亚 玛利亚 人物','Oil':'油灯','Open':'篮子','Resting':'席子','Sample':'植被 石块 样本',
         'Sheep':'羊','Street':'建筑 街道','Swaddled':'婴孩 人物','Threshold':'门槛','Water':'水壶',
         'Weathered':'石墙','Wick':'灯芯','Wood bowl':'木碗','Worn':'旧布'}
EGYPT = {'JAR':'clay jar','GRA':'grain','SLO':'granary','TRE':'date palm','INK':'writing',
         'TLS01':'ladder 梯子','TLS02':'basket','RB06':'basket','RB07':'basket','RB08':'wood bowl',
         'RB09':'wood bowl','RB10':'clay jar','FUR':'desk','BAG':'sack','ACT':'insert hands'}

def records(packs):
    seen = set()
    for pack in packs:
        count = 0
        for key in ('guide','rights','catalog','checksum','preview'):
            if not (ROOT / pack[key].split('#')[0]).is_file():
                raise FileNotFoundError(pack[key])
        with (ROOT / pack['catalog']).open(encoding='utf-8-sig', newline='') as f:
            for r in csv.DictReader(f):
                if not all(r[k] == v for k,v in pack['selection'].items()):
                    continue
                name = r['collection']
                code = r.get('id') or pack['id'] + '/' + quote(name, safe='')
                if code in seen or not code.startswith(pack['id']+'/'):
                    raise ValueError(code)
                seen.add(code)
                lib = r.get('library') or pack['library']
                hints = {'bethlehem-watch':WATCH,'egypt-gen41':EGYPT}.get(pack['id'],{})
                terms = ' '.join(v for k,v in hints.items() if name.startswith(k))
                terms += ' ' + pack.get('passage_zh','')
                yield dict(id=code, place=pack['place'], collection=name, library=lib,
                           topic=' '.join([r.get('location') or r.get('theme',''), r.get('category',''), terms]).strip(),
                           passage=pack['passage'], reference=pack['reference'], release=pack['tag'], notes=r.get('description',''))
                count += 1
        if count != pack['count']:
            raise ValueError((pack['id'], count, pack['count']))

def build(rows, packs, check):
    out = io.StringIO()
    writer = csv.DictWriter(out,fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    template = (ROOT/'templates/library.html').read_text(encoding='utf8')
    data = json.dumps(rows,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    cards = ''.join(f'<a href="{escape(p["download"])}"><img src="{escape(p["preview"])}" alt=""><b>{escape(p["place"])}</b> · {p["count"]} ↓<small>{escape(p["passage"])} · {escape(p["tag"])}</small></a>' for p in packs)
    html = template.replace('<!--cards-->',cards).replace('/*data*/',data)
    for path, text in [('Library.html',html), ('catalog/library.csv',out.getvalue())]:
        if check:
            if (ROOT/path).read_bytes()!=text.encode():
                raise ValueError('Rebuild '+path)
        else:
            (ROOT/path).write_bytes(text.encode())
    print('Checked' if check else 'Indexed',len(rows),'collections')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument('--build',action='store_true')
    actions.add_argument('--check',action='store_true')
    parser.add_argument('terms',nargs='*')
    args = parser.parse_args()
    packs = json.loads((ROOT/'library.json').read_bytes())['packs']
    rows = list(records(packs))
    if args.build or args.check:
        build(rows,packs,args.check)
    else:
        for row in rows:
            if all(t.casefold() in ' '.join(row.values()).casefold() for t in args.terms):
                print(row['release'],row['library'],row['collection'],sep=' | ')
