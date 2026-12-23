# one GET per club link, one host at a time, 8 hosts at once; three answers: OK, BROKEN, COULD NOT TELL
import json,re,sys,time,collections,concurrent.futures as cf,urllib.parse as up
import requests
d=json.load(open('data/club_facts.json'))['records']; fix=json.load(open('_build/copy_fixes.json'))
use=collections.defaultdict(list)
import glob; pages=''.join(open(f).read() for f in glob.glob('indoor-tennis/*/index.html'))
ids=set(re.findall(r'<li class="club" id="([^"]+)"',pages))
for r in d:
    if r['id'] not in ids: continue
    f={**r['facts'],**fix.get(r['id'],{})}
    for k in ('website','bookingURL'):
        if f.get(k) and not(k=='bookingURL' and f['publicPlay'] not in('yes','limited')): use[f[k]].append((r['id'],k))
print(len(ids),'clubs',len(use),'links',flush=True)
hosts=collections.defaultdict(list)
for u in use: hosts[up.urlsplit(u).netloc.lower().replace('www.','')].append(u)
H={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0 Safari/537.36','Accept':'text/html,*/*','Accept-Language':'en-US,en'}
def one(u):
    for i in range(2):
        try:
            r=requests.get(u,headers=H,timeout=25,stream=True); t=''
            if r.status_code==200: t=next(r.iter_content(60000),b'').decode('utf8','replace')
            r.close(); m=re.search(r'<title[^>]*>(.*?)</title>',t,re.S|re.I); return (r.status_code,r.url,(m.group(1).strip()[:90] if m else ''))
        except Exception as e: err=(0,u,type(e).__name__+' '+str(e)[:110]); time.sleep(4)
    return err
def host(us):
    o={}
    for u in us: o[u]=one(u); time.sleep(1.2)
    return o
res={}
with cf.ThreadPoolExecutor(8) as ex:
    for o in ex.map(host,sorted(hosts.values(),key=len,reverse=True)): res.update(o)
json.dump({u:[*res[u],use[u]] for u in res},open('/tmp/links.json','w'),indent=1)
print(collections.Counter(v[0] for v in res.values()))
