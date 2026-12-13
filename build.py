import re,json,yaml,glob,os
D='/home/claude/src/docs/docs'
secs=[]
def add(level,name,path):
    src=open(path).read()
    imports={m[0]:m[1] for m in re.findall(r'^import (\w+) from "([^"]+\.yml)";',src,re.M)}
    src=re.sub(r'^---.*?^---\n','',src,flags=re.S|re.M)
    src=re.sub(r'^import .*$','',src,flags=re.M)
    cur=None
    for line in src.split('\n'):
        m=re.match(r'^(#{2,4})\s+(.*)',line)
        if m:
            if m[2] in ('Conventions','Special Moves','General Principles','General Strategy','Challenge Questions'): cur=None; continue
            cur={'id':f's{len(secs)}','level':level,'title':m[2].replace('_',''),'text':'','ex':[]};secs.append(cur);continue
        x=re.match(r'^\s*<(\w+)\s*/>',line)
        if x and x[1] in imports:
            if cur:
                y=yaml.safe_load(open(os.path.normpath(os.path.join(os.path.dirname(path),imports[x[1]]))))
                cur['text']+=f'\n[[EX{len(cur["ex"])}]]\n';cur['ex'].append(y)
            continue
        if cur is None and line.strip():
            cur={'id':f's{len(secs)}','level':level,'title':name,'text':'','ex':[]};secs.append(cur)
        if cur: cur['text']+=line+'\n'
add(0,"Beginner's guide",D+'/beginner.mdx')
for f in sorted(glob.glob(D+'/beginner/*.mdx')): add(0,"Beginner's guide",f)
for n in range(1,26): add(n,f'Level {n}',f'{D}/level-{n}.mdx')
secs=[s for s in secs if s['text'].strip()]
for s in secs: s['text']=re.sub(r'\n{3,}','\n\n',s['text']).strip()
json.dump(secs,open('rules.json','w'),separators=(',',':'))
print(len(secs),os.path.getsize('rules.json'),[ (s['level'],s['title']) for s in secs if 'Charm' in s['title'] or '5 Color' in s['title'] or s['level']==0][:14])
