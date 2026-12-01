import json,sys
for f in sys.argv[1:]:
  d=json.load(open(f'data/{f}.json'));print('==',f,d['title'])
  print('F:',' | '.join(c['q'][:40] for c in d['flash']))
  for c in d['deep']: print('D:',c['title'],'[',len(c['body']),']')
  for k in ['quiz','tf','match','fill','open']:
    for q in d.get(k,[]): print(' ',k,'|',q.get('src',''),'|',(q.get('q') or q.get('text',''))[:55])
