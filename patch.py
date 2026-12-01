import json,sys
f=sys.argv[1];p=json.load(sys.stdin);d=json.load(open(f'data/{f}.json'))
if 'deep' in p: d['deep']=p['deep'] if p.get('replace_deep') else d['deep']+p['deep']
for k in ['flash','quiz','tf','match','fill','open']:
  if k in p:
    if p.get('replace_'+k): d[k]=p[k]
    else: d[k]=d.get(k,[])+p[k]
for k in p.get('drop',[]):
  kind,idx=k.split(':');d[kind].pop(int(idx))
json.dump(d,open(f'data/{f}.json','w'),ensure_ascii=False,indent=0);print('ok',f,{k:len(v) for k,v in d.items() if isinstance(v,list)})
