# Legger til norsk navn etter latinske termer (og latin etter norske) i flashcards fra kort 11.
import json,re,glob,os,sys
# latin -> (norsk visningsnavn, norsk stamme-regex for å oppdage norsk / evt. for omvendt)
L = {
# skjelett
"humerus":("overarmsbeinet",r"overarmsbein\w*"),"radius":("spolebeinet",r"spolebein\w*"),"ulna":("albuebeinet",r"albuebein\w*"),
"femur":("lårbeinet",r"lårbein\w*"),"tibia":("skinnebeinet",r"skinnebein\w*"),"fibula":("leggbeinet",r"leggbein\w*"),
"patella":("kneskjellet",r"kneskjell\w*"),"clavicula":("kragebeinet",r"kragebein\w*"),"scapula":("skulderbladet",r"skulderblad\w*"),
"sternum":("brystbeinet",r"brystbein\w*"),"columna":("ryggsøylen",r"ryggsøyl\w*"),"columna vertebralis":("ryggsøylen",r"ryggsøyl\w*"),
"cranium":("hodeskallen",r"hodeskall\w*"),"sacrum":("korsbeinet",r"korsbein\w*"),"os sacrum":("korsbeinet",r"korsbein\w*"),
"os coccygis":("halebeinet",r"halebein\w*"),"costae":("ribbeina",r"ribbe\w*"),"os coxae":("hoftebeinet",r"hoftebein\w*"),
"os ilium":("tarmbeinet",r"tarmbein\w*"),"os pubis":("skambeinet",r"skambein\w*"),"os ischii":("setebeinet",r"setebein\w*"),
"calcaneus":("hælbeinet",r"hælbein\w*"),"talus":("ankelbeinet",r"ankelbein\w*"),"caput femoris":("lårbeinshodet",r"lårbeinshod\w*"),
"collum femoris":("lårhalsen",r"lårhals\w*"),"axis":("andre halsvirvel",r"andre halsvirvel"),"atlas":("første halsvirvel",r"første halsvirvel"),
"mandibula":("underkjeven",r"underkjeve\w*"),"maxilla":("overkjeven",r"overkjeve\w*"),"pelvis":("bekkenet",r"bekken\w*"),
"nucleus pulposus":("geléaktig kjerne",r"kjerne"),"anulus fibrosus":("fibrøs ring",r"ring"),
# muskler
"m. trapezius":("kappemuskelen",r"kappemuskel\w*"),"m. pectoralis major":("den store brystmuskelen",r"brystmuskel\w*"),
"m. deltoideus":("deltamuskelen",r"deltamuskel\w*"),"m. biceps brachii":("den tohodete overarmsmuskelen",r"tohodet\w*"),
"m. triceps brachii":("den trehodete overarmsmuskelen",r"trehodet\w*"),"m. quadriceps femoris":("den firehodete lårmuskelen",r"firehodet\w*"),
"quadriceps femoris":("den firehodete lårmuskelen",r"firehodet\w*"),"m. rectus abdominis":("den rette bukmuskelen",r"rette bukmuskel\w*"),
"rectus abdominis":("den rette bukmuskelen",r"rette bukmuskel\w*"),"m. latissimus dorsi":("den brede ryggmuskelen",r"brede ryggmuskel\w*"),
"m. gluteus maximus":("den store setemuskelen",r"store setemuskel\w*"),"m. gluteus medius":("den mellomste setemuskelen",r"mellomste setemuskel\w*"),
"m. triceps surae":("leggmuskelen",r"leggmuskel\w*"),"m. sternocleidomastoideus":("kopivendermuskelen",r"kopivender\w*"),
"diafragma":("mellomgulvet",r"mellomgulv\w*"),
# kar
"aorta":("hovedpulsåren",r"hovedpulsår\w*"),"v. cava":("hulvenen",r"hulven\w*"),"v. cava superior":("øvre hulvene",r"øvre hulven\w*"),
"v. cava inferior":("nedre hulvene",r"nedre hulven\w*"),"a. carotis communis":("felles halspulsåre",r"halspulsår\w*"),
"a. carotis":("halspulsåren",r"halspulsår\w*"),"v. jugularis":("halsvenen",r"halsven\w*"),"v. jugularis interna":("indre halsvene",r"halsven\w*"),
"a. subclavia":("kragebeinsarterien",r"kragebeinsarteri\w*"),"v. subclavia":("kragebeinsvenen",r"kragebeinsven\w*"),
"a. brachialis":("overarmsarterien",r"overarmsarteri\w*"),"a. radialis":("spolebeinsarterien",r"spolebeinsarteri\w*"),
"a. femoralis":("lårarterien",r"lårarteri\w*"),"a. poplitea":("knehasearterien",r"knehase\w*"),"a. pulmonalis":("lungearterien",r"lungearteri\w*"),
"truncus pulmonalis":("lungearteriestammen",r"lungearterie\w*"),"vv. pulmonales":("lungevenene",r"lungeven\w*"),
"v. portae":("portåren",r"portåre\w*|portven\w*"),"a. renalis":("nyrearterien",r"nyrearteri\w*"),"v. renalis":("nyrevenen",r"nyreven\w*"),
"a. temporalis":("tinningarterien",r"tinningarteri\w*"),"a. dorsalis pedis":("fotryggarterien",r"fotrygg\w*"),
"a. tibialis posterior":("bakre leggarterie",r"leggarteri\w*"),"aa. coronariae":("kransarteriene",r"kransarteri\w*|koronararteri\w*"),
"ductus thoracicus":("brystgangen",r"brystgang\w*"),"truncus coeliacus":("bukarteriestammen",r"bukarterie\w*"),
"a. mesenterica superior":("øvre tarmkrøsarterie",r"tarmkrøs\w*"),"a. iliaca communis":("felles hoftearterie",r"hoftearteri\w*"),
"circulus arteriosus":("Willis' ring",r"willis"),"a. vertebralis":("ryggvirvelarterien",r"virvelarteri\w*"),
# nerver/hjerne
"n. vagus":("vandrenerven",r"vandrenerv\w*"),"n. opticus":("synsnerven",r"synsnerv\w*"),"n. phrenicus":("mellomgulvsnerven",r"mellomgulvsnerv\w*"),
"n. ischiadicus":("setenerven",r"setenerv\w*|isjias\w*"),"n. medianus":("midtnerven",r"midtnerv\w*"),"n. ulnaris":("albuenerven",r"albuenerv\w*"),
"n. radialis":("spolebeinsnerven",r"spolebeinsnerv\w*"),"n. facialis":("ansiktsnerven",r"ansiktsnerv\w*"),"n. trigeminus":("trillingnerven",r"trillingnerv\w*"),
"n. oculomotorius":("øyebevegelsesnerven",r"øyebevegelsesnerv\w*"),"n. vestibulocochlearis":("hørsels- og likevektsnerven",r"likevektsnerv\w*"),
"n. olfactorius":("luktenerven",r"luktenerv\w*"),"n. hypoglossus":("tungenerven",r"tungenerv\w*"),
"cerebrum":("storhjernen",r"storhjern\w*"),"cerebellum":("lillehjernen",r"lillehjern\w*"),"medulla oblongata":("den forlengede marg",r"forlengede marg"),
"medulla spinalis":("ryggmargen",r"ryggmarg\w*"),"corpus callosum":("hjernebjelken",r"hjernebjelk\w*"),"hippocampus":("sjøhesten",r"sjøhest\w*"),
"dura mater":("den harde hjernehinnen",r"harde hjernehinne\w*"),"pia mater":("den bløte hjernehinnen",r"bløte hjernehinne\w*"),
"araknoidea":("spindelvevshinnen",r"spindelvev\w*"),"arachnoidea":("spindelvevshinnen",r"spindelvev\w*"),
"plexus choroideus":("årefletningen",r"årefletning\w*"),"cortex":("barken",r"bark\w*"),
# sanser
"cornea":("hornhinnen",r"hornhinne\w*"),"iris":("regnbuehinnen",r"regnbuehinne\w*"),"choroidea":("årehinnen",r"årehinne\w*"),
"retina":("netthinnen",r"netthinne\w*"),"sclera":("senehinnen",r"senehinne\w*"),"cochlea":("sneglehuset",r"sneglehus\w*"),
"macula lutea":("gule flekk",r"gule flekk"),"fovea centralis":("synsgropen",r"synsgrop\w*"),"lens":("linsen",r"linse\w*"),
"auris media":("mellomøret",r"mellomøre\w*"),"membrana tympani":("trommehinnen",r"trommehinne\w*"),
# hjerte/lunge
"atrium":("forkammer",r"forkamm\w*"),"atria":("forkamrene",r"forkamr\w*"),"ventriculus":("hjertekammer",r"hjertekamm\w*|kammer\w*|kamr\w*"),
"apex":("hjertespissen",r"hjertespiss\w*|spiss\w*"),"septum":("skilleveggen",r"skillevegg\w*"),"pericardium":("hjerteposen",r"hjertepose\w*"),
"perikard":("hjerteposen",r"hjertepose\w*"),"myokard":("hjertemuskelen",r"hjertemuskel\w*"),"endokard":("hjertets innerste lag",r"innerste lag"),
"chordae tendineae":("senetråder",r"senetråd\w*"),"trachea":("luftrøret",r"luftrør\w*"),"trakea":("luftrøret",r"luftrør\w*"),
"larynx":("strupehodet",r"strupehod\w*"),"pharynx":("svelget",r"\bsvelg(?:et|ets)?\b"),"epiglottis":("strupelokket",r"strupelokk\w*"),
"bronchi":("bronkiene",r"bronki\w*"),"pleura parietalis":("brysthinnen",r"brysthinne\w*"),"pleura visceralis":("lungehinnen",r"lungehinne\w*"),
"pleura":("pleura",r"brysthinne\w*|lungehinne\w*"),"mediastinum":("midtre brystrom",r"midtre brystrom"),"cavum nasi":("nesehulen",r"nesehul\w*"),
"sinus maxillaris":("kjevebihulen",r"kjevebihul\w*"),"sinus frontalis":("pannebihulen",r"pannebihul\w*"),"alveoli":("lungeblærene",r"lungeblær\w*"),
# fordøyelse/nyre
"duodenum":("tolvfingertarmen",r"tolvfingertarm\w*"),"jejunum":("tomtarmen",r"tomtarm\w*"),"ileum":("krummtarmen",r"krum+tarm\w*|nedre del av tynntarm\w*"),
"colon":("tykktarmen",r"tykktarm\w*"),"colon sigmoideum":("S-tarmen",r"s-tarm\w*"),"rektum":("endetarmen",r"endetarm\w*"),"rectum":("endetarmen",r"endetarm\w*"),
"anus":("endetarmsåpningen",r"endetarmsåpning\w*"),"appendix":("blindtarmens vedheng",r"vedheng\w*|blindtarm\w*"),"caecum":("blindtarmen",r"blindtarm\w*"),
"oesophagus":("spiserøret",r"spiserør\w*"),"øsofagus":("spiserøret",r"spiserør\w*"),"ventriculus gaster":("magesekken",r"magesekk\w*"),
"gaster":("magesekken",r"magesekk\w*"),"pylorus":("nedre magemunn",r"nedre magemunn\w*|portvakt\w*"),"cardia":("øvre magemunn",r"øvre magemunn\w*"),
"fundus":("magesekkens kuppel",r"kuppel\w*"),"antrum":("nedre del av magesekken",r"nedre del"),"hepar":("leveren",r"lever\b|leveren"),
"pancreas":("bukspyttkjertelen",r"bukspyttkjertel\w*"),"pankreas":("bukspyttkjertelen",r"bukspyttkjertel\w*"),"vesica fellea":("galleblæren",r"galleblær\w*"),
"ductus choledochus":("felles gallegang",r"gallegang\w*"),"ductus pancreaticus":("bukspyttgangen",r"bukspyttgang\w*"),"peritoneum":("bukhinnen",r"bukhinne\w*"),
"glandula parotis":("ørespyttkjertelen",r"ørespyttkjertel\w*"),"parotis":("ørespyttkjertelen",r"ørespyttkjertel\w*"),
"glandula submandibularis":("underkjevespyttkjertelen",r"underkjevespytt\w*"),"submandibularis":("underkjevespyttkjertelen",r"underkjevespytt\w*"),
"sublingualis":("tungespyttkjertelen",r"tungespytt\w*"),"taeniae coli":("tykktarmens lengdebånd",r"lengdebånd\w*"),"taeniae":("lengdebånd",r"lengdebånd\w*"),
"ren":("nyren",r"nyre\w*"),"pelvis renalis":("nyrebekkenet",r"nyrebekken\w*"),"vesica urinaria":("urinblæren",r"urinblær\w*"),
"ureter":("urinlederen",r"urinleder\w*"),"urethra":("urinrøret",r"urinrør\w*"),"glomerulus":("kapillærnøste",r"kapillærnøst\w*|nøste\w*"),
"tubulus":("nyrekanal",r"nyrekanal\w*|kanal\w*"),
# hud, kjønn, annet
"epidermis":("overhuden",r"overhud\w*"),"dermis":("lærhuden",r"lærhud\w*"),"subcutis":("underhuden",r"underhud\w*"),"cutis":("huden",r"\bhud\w*"),
"thymus":("brisselen",r"brissel\w*"),"lien":("milten",r"milt\w*"),"glandula thyroidea":("skjoldbruskkjertelen",r"skjoldbrusk\w*"),
"hypofyse":("hjernevedhenget",r"hjernevedheng\w*"),"uterus":("livmoren",r"livmor\w*"),"cervix":("livmorhalsen",r"livmorhals\w*"),
"ovarium":("eggstokken",r"eggstokk\w*"),"tuba uterina":("egglederen",r"eggleder\w*"),"vagina":("skjeden",r"skjede\w*"),
"skrotum":("pungen",r"pung\w*"),"scrotum":("pungen",r"pung\w*"),"testis":("testikkelen",r"testik\w*"),"epididymis":("bitestikkelen",r"bitestik\w*"),
"ductus deferens":("sædlederen",r"sædleder\w*"),"prostata":("blærehalskjertelen",r"blærehals\w*"),"placenta":("morkaken",r"morkak\w*"),
"genus":("kneet",r"\bkne\b|kneet|kneleddet"),"articulatio genus":("kneleddet",r"kneledd\w*"),"menisci":("menisker",r"menisk\w*"),
"palma":("håndflaten",r"håndflat\w*"),"planta":("fotsålen",r"fotsål\w*"),
}
# Norsk->latin bare for disse (tydelige anatomiske navn)
REV = {k for k in L if k.split()[0] in ("humerus","radius","ulna","femur","tibia","fibula","patella","clavicula","scapula","sternum","cranium","sacrum","calcaneus","mandibula","maxilla","m.","a.","v.","n.","aorta","cerebrum","cerebellum","cornea","retina","cochlea","trachea","larynx","pharynx","epiglottis","duodenum","jejunum","oesophagus","pylorus","peritoneum","epidermis","dermis","subcutis","thymus","uterus","cervix","ovarium","placenta","diafragma","mediastinum")}
REV -= {"a. carotis","v. cava","v. jugularis interna","columna","araknoidea"}
NOREV_STEM={"diafragma":r"mellomgulv\w*"}
keys=sorted(L,key=len,reverse=True)
def ci(w): return re.escape(w).replace(r"\ ",r"\s+")
def proc_text(t):
    done=set()
    def ok_at(t,st,en):
        # ikke inni tag
        lt=t.rfind('<',0,st); gt=t.rfind('>',0,st)
        if lt>gt: return False
        before=re.sub(r'<[^>]+>','',t[:st])
        if before.count('(')>before.count(')'): return False
        after=re.sub(r'<[^>]+>','',t[en:]).lstrip()
        if after.startswith('('): return False
        return True
    def insert(t,pat,txt):
        for m in re.finditer(pat,t,flags=re.I):
            if ok_at(t,m.start(),m.end()):
                en=m.end()
                mm=re.match(r'(?:</[^>]+>)*',t[en:]); en+=mm.end()
                return t[:en]+txt+t[en:],True
        return t,False
    for k in keys:
        nor,stem=L[k]
        plain=re.sub(r'<[^>]+>','',t)
        lat_pat=r'(?<![\w.])'+ci(k)+r'(?![\w-])(?!\s+[a-z]*(?:is|us|um|ae|ens|a)\b)'
        has_lat=re.search(lat_pat,plain,flags=re.I)
        has_nor=re.search(stem,plain,flags=re.I)
        if has_lat and any(k in d for d in done): continue
        if has_lat and not has_nor:
            t,ok=insert(t,lat_pat,f" ({nor})")
            if ok: done.add(k)
        elif has_nor and not has_lat and k in REV:
            rs=stem.replace(r'\w*', r'(?:et|ets|en|ens|a|ene|er)?\b')
            t,ok=insert(t,r'(?<![\w])(?:'+rs+r')',f" ({k})")
            if ok: done.add(k)
    return t
if __name__=='__main__':
    man=json.load(open('manifest.json'));n=0;changed=0;log=[]
    for c in man['chapters']:
        for i,_ in enumerate(c['pages'],1):
            p=f"data/{c['n']:02d}-{i:02d}.json"
            if not os.path.exists(p):continue
            d=json.load(open(p));mod=False
            for f in d.get('flash',[]):
                n+=1
                if n<=10:continue
                for fld in('q','a'):
                    new=proc_text(f[fld])
                    if new!=f[fld]:
                        log.append(f"{n} {fld}: {re.sub('<[^>]+>','',f[fld])}  →  {re.sub('<[^>]+>','',new)}");f[fld]=new;mod=True;changed+=1
            if mod and '--write' in sys.argv: json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
    print(changed);open('/tmp/latlog.txt','w').write('\n'.join(log))
