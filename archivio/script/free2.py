import re,subprocess,sys,os,time,json,concurrent.futures as c
T0=time.time()
def cu(u):
    r=subprocess.run(['curl','-sL','-m','15','-w','\n%{http_code}',u],capture_output=True).stdout.decode('utf8','ignore'); b,_,s=r.rpartition('\n'); return b,s
DB=json.load(open('mkdb.json')) if os.path.exists('mkdb.json') else {}
ids={};bad=0
def s(q): 
    b,st=cu(f'https://mixkit.co/free-stock-video/{q}/'); return st,re.findall(r'href="/free-stock-video/([a-z0-9-]+)-(\d+)/"',b)
with c.ThreadPoolExecutor(3) as e:
    for st,r in e.map(s,sys.argv[1:]):
        bad+=st!='200'
        for a,b in r: ids.setdefault(b,a)
def f(b):
    if b in DB or time.time()-T0>85: return
    h,st=cu(f'https://mixkit.co/free-stock-video/x-{b}/')
    if st=='200': DB[b]=[ids[b],'data-license="videoFree"' in h]
with c.ThreadPoolExecutor(4) as e: list(e.map(f,ids))
json.dump(DB,open('mkdb.json','w'))
ok=[b for b in ids if DB.get(b,[0,0])[1]]
print('search bad',bad,'ids',len(ids),'known',sum(b in DB for b in ids),'free',len(ok)); print(' | '.join(f'{b}:{ids[b][:46]}' for b in ok))
