"""Crawl a Quartz Pages build with the repository prefix and case-sensitive paths."""
import argparse
import collections
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote, quote

BASE = 'https://bobdiscuits.github.io/marathon-brane/'
class Doc(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
    def handle_starttag(self, tag, pairs):
        a = dict(pairs)
        if a.get('id'):
            self.ids.add(a['id'])
        if tag == 'a' and a.get('name'):
            self.ids.add(a['name'])
        if tag in ('link','a','img','script','source'):
            key = 'href' if tag in ('link','a') else 'src'
            if a.get(key):
                self.links.append((tag, a[key]))
        if tag == 'video':
            for key in ('src','poster'):
                if a.get(key): self.links.append(('video-'+key,a[key]))
        if tag == 'meta' and (a.get('property') in ('og:image','og:image:url','og:url') or a.get('name')=='twitter:image') and a.get('content'):
            self.links.append(('share metadata',a['content']))
        if tag == 'meta' and a.get('http-equiv','').lower() == 'refresh':
            content = a['content'].split('url=',1)
            if len(content) == 2: self.links.append(('redirect',content[1]))

def crawl(root):
    files={f.relative_to(root).as_posix():f for f in root.rglob('*') if f.is_file()}
    docs={}
    for name,path in files.items():
        if name.endswith('.html'):
            parser=Doc()
            parser.feed(path.read_text())
            docs[name]=parser
    errors=[]
    counts=collections.Counter()
    for name,doc in docs.items():
        src= name[:-10] if name.endswith('index.html') and (name=='index.html' or name.endswith('/index.html')) else name[:-5]
        for tag,link in doc.links:
            url=urlsplit(urljoin(BASE+quote(src),link))
            if url.scheme not in ('http','https') or url.netloc!=urlsplit(BASE).netloc:continue
            counts[tag]+=1
            path=unquote(url.path)
            prefix=urlsplit(BASE).path
            if path == prefix.rstrip('/'):
                path = prefix
            if not path.startswith(prefix):
                errors.append(('outside-base',name,tag,link,path));continue
            target=path[len(prefix):]
            if not target or target.endswith('/'):
                candidates=[target+'index.html']
            else:
                candidates=[target,target+'.html',target+'/index.html']
            dest=next((c for c in candidates if c in files),None)
            if not dest:
                errors.append(('absent-path',name,tag,link,target));continue
            if url.fragment and dest in docs:
                fragment=unquote(url.fragment)
                counts['fragment']+=1
                if fragment not in docs[dest].ids and fragment.lower()!='top' and ':~:text=' not in fragment:
                    errors.append(('absent-fragment',name,tag,link,dest+'#'+fragment))
    print(f'{len(docs)} HTML documents, {len(files)} files, {dict(counts)}, {len(errors)} errors')
    for kind,n in collections.Counter(e[0] for e in errors).most_common(): print(kind,n)
    for row,n in collections.Counter((e[0],e[4]) for e in errors).most_common(25):print(n,*row)
    return dict(documents=len(docs),files=len(files),counts=counts,errors=errors)
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path, nargs="?", default=Path("public"))
    parser.add_argument("--json", type=Path, help="Also save the detailed result as JSON.")
    args = parser.parse_args()
    if not (args.site / "index.html").is_file():
        parser.error("Build the site first or supply the generated output directory.")
    result = crawl(args.site)
    if args.json:
        args.json.write_text(json.dumps(result, indent=2) + "\n")
    raise SystemExit(1 if result["errors"] else 0)
