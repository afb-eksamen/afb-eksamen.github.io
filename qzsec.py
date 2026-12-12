import json,glob,re,os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
D=json.load(open('site/data.json'))
strip=lambda s:re.sub(r'<[^>]+>',' ',str(s))
secs=[]  # (ch,si,title,text)
for c in D['chapters']:
    for si,s in enumerate(c['sections']):
        f=f"data/{c['n']:02d}-{si+1:02d}.json"
        raw=json.load(open(f)) if os.path.exists(f) else {}
        assert raw.get('title',s['title'])==s['title'],(f,raw.get('title'),s['title'])
        txt=[s['title']]*6
        for x in raw.get('flash',[]): txt+= [x.get('q',''),x.get('a','')]
        for x in raw.get('deep',[]): txt+= [x.get('title',''),x.get('body','')]
        for x in raw.get('open',[]): txt+= [str(x.get('q','')),str(x.get('a',''))[:600]]
        secs.append((c['n'],si,s['title'],strip(' '.join(map(str,txt)))))
TOP={"Grunnbegreper og genetikk":[1,4,2],"Cellebiologi":[3,5,4,2],"Energiomsetning":[17,2],"Nervesystemet":[6],"Sanser":[7],"Hormoner":[8],"Hjerte og sirkulasjon":[10,11],"Blod og immunologi":[12,13],"Respirasjon":[9],"Nyrer":[14],"Væske og syre-base":[15],"Fordøyelse":[16],"Hud og temperatur":[19,18],"Muskel og skjelett":[20,21],"Forplantning":[22]}
Q=json.load(open('/tmp/qz.json'))
vec=TfidfVectorizer(analyzer='char_wb',ngram_range=(4,6),sublinear_tf=True,min_df=1)
X=vec.fit_transform([s[3].lower() for s in secs]+[(x['s']+' '+(' '.join(re.findall(r'[*_]([^*_]+)[*_]',x['q']))+' ')*5+x['q']+' '+x['a']).lower() for x in Q])
S=X[:len(secs)];QX=X[len(secs):]
sim=cosine_similarity(QX,S)
out={};rows=[]
for i,x in enumerate(Q):
    cand=[j for j,s in enumerate(secs) if s[0] in TOP[x['t']]]
    GEN={'nervesystemet','hjertet','blodet','nyrene','huden','musklene','skjelettet','forplantning','fordøyelse','fordøyelsessystemet','hormoner','sanser','sansene','cellen','celler','kretsløp','kretsløpet','systemet','og','av','det','den'}
    sw=[w[:5] for w in re.findall(r'[a-zæøå]+',x['s'].lower()) if len(w)>=4 and w not in GEN]
    def sc(j):
        tw=[w[:5] for w in re.findall(r'[a-zæøå]+',secs[j][2].lower())]
        return sim[i,j]+0.12*sum(1 for w in sw if w in tw)
    j=max(cand,key=sc)
    OV=[('senker _blodsukkeret_',8,'Insulin og glukagon'),('som øker _blodglukosen_',8,'Insulin og glukagon'),('Hva er *anatomi*',1,'Plan og retninger'),('Hva er *fysiologi*',1,'Plan og retninger'),
        ('tilbakekobling*',3,'Homeostase'),('det primære _synssenteret_',7,'Synet'),('Hva er *eksocytose*',3,'Transport over cellemembranen'),('Hva er *en synapse*',6,'Synapser og nevrotransmittere'),
        ('signalsubstans (nevrotransmitter)',6,'Synapser og nevrotransmittere'),('små *luftblærene*',9,'Luftveisveggen og alveolene'),('*lungelapper*',9,'Øvre og nedre luftveier'),('_melkeproduksjonen_',22,'Befruktning, morkake og svangerskap')]
    for sub,ch,ti in OV:
        if sub in x['q']:
            jj=[k for k,t in enumerate(secs) if t[0]==ch and t[2]==ti];assert jj,(ch,ti);j=jj[0]
    out[x['k']]=f"{secs[j][0]}-{secs[j][1]}"
    rows.append((x['t'],x['s'],x['q'][:70],secs[j][0],secs[j][2],round(sim[i,j],3)))
json.dump(out,open('/tmp/qzsec.json','w'),ensure_ascii=False)
import collections
import collections
agg=collections.defaultdict(collections.Counter)
for r in rows: agg[(r[0],r[4])][r[1]]+=1
import sys
W=sys.argv[1:]
for r in rows:
    if any((w==r[1] or w==r[4]) for w in W): print(r[1],'|',r[2],'=>',r[4])
