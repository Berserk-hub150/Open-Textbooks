import json,sys,html,re
from pathlib import Path
from urllib.parse import urlsplit
p=Path(__file__).resolve().parent
data=json.loads((p/'books.json').read_text(encoding='utf-8'))
rows=data['books']
seen=set()
groups={}
for b in rows:
    for field in ('topic','title','source','url','note'):
        if not b[field].strip() or any(c in b[field] for c in '|\n<>[]'):
            raise ValueError(b)
    u=urlsplit(b['url'])
    if u.scheme!='https' or not u.hostname or u.netloc!=u.hostname or b['url'] in seen or re.search(r'[\s()]',b['url']):
        raise ValueError(b)
    seen.add(b['url'])
    groups.setdefault(b['topic'],[]).append(b)
title=data['title']
md=f"""# {title}

{data['intro']}

**{len(rows)} entries** · {len(groups)} sections · [Catalog data](books.json) · [Contribute](CONTRIBUTING.md)

## Reading route

{data['route']}

"""
for topic,items in groups.items():
    md+=f'## {topic}\n\nTitle | Author or source | Reading note\n---|---|---\n'
    for b in items:
        md+='[{title}]({url}) | {source} | {note}\n'.format(**b)
    md+='\n'
md+='## Search offline\n\nDownload the repository and open `index.html` in your browser. The index works offline. Reading the linked works requires a connection. Each source sets its own reuse terms.\n'
page=(p/'template.html').read_text(encoding='utf-8')
cards=''
for i,b in enumerate(rows,1):
    cards+='<article><small>{:02} / {topic}</small><h2><a href="{url}">{title}</a></h2><em>{source}</em><p>{note}</p></article>'.format(i,**{k:html.escape(v) for k,v in b.items()})
for k in ('title','intro','route','color','section'):
    page=page.replace('@'+k+'@',html.escape(data[k]))
page=page.replace('@cards@',cards)
for file,s in [('README.md',md),('index.html',page)]:
    if '--check' in sys.argv:
        if (p/file).read_text(encoding='utf-8')!=s: raise SystemExit('Rebuild '+file)
    else: (p/file).write_text(s,encoding='utf-8')
if '--links' in sys.argv:
    from urllib.request import urlopen,Request
    from concurrent.futures import ThreadPoolExecutor
    def check(url):
        try:
            with urlopen(Request(url,headers={'User-Agent':'BookCatalogLinkCheck/1.0'}),timeout=20) as r:
                if not r.read(1): raise ValueError('empty response')
        except Exception as e:
            print(url,e)
            return False
        return True
    with ThreadPoolExecutor(3) as pool:
        if not all(list(pool.map(check,sorted(seen)))): sys.exit('Review flagged URLs manually')
