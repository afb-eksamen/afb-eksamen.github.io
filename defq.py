# Lager site/quizdef.js: definisjonsspørsmål (Hva er …?) for Skriv svaret, i alle temaer.
# (tema, undertema, begrep, nøkkelordgrupper, antall grupper som må treffe, fasit, forklaring)
import json
D = []
X = {'en vene': ['bort fra', 'ut fra', 'fra hjertet'], 'en arterie': ['til hjertet', 'mot hjertet', 'tilbake til'], 'mitose': ['kjonnscell', '23', 'haploid', 'halv'], 'meiose': ['identisk'], 'anabolisme': ['bryter ned', 'nedbryt'], 'acidose': ['hoy ph', 'for hoy', 'basisk', 'over 7 45'], 'diastole': ['trekker seg sammen', 'kontraher'], 'eksocytose': ['inn i cellen', 'tar opp', 'opptak'], 'hypotermi': ['for hoy', 'hoy temperatur']}
def d(t, s, term, k, n, fasit, e=''):
    q = dict(t=t, s=s, q=f"Hva er *{term}*?", k=k, n=n, d=fasit, e=e, h='Definisjon')
    if term in X: q['x'] = X[term]
    D.append(q)

T = 'Grunnbegreper og genetikk'
d(T, 'Grunnbegreper', 'anatomi', [['oppbygning', 'bygning', 'struktur', 'bygd opp', 'form', 'hvordan kroppen ser ut']], 1,
  'Læren om kroppens oppbygning (struktur).', 'Fysiologi er læren om hvordan kroppen fungerer.')
d(T, 'Grunnbegreper', 'fysiologi', [['funksjon', 'fungerer', 'virker', 'prosesser']], 1,
  'Læren om hvordan kroppen og organene fungerer.')
d(T, 'Grunnbegreper', 'negativ tilbakekobling', [['motvirk', 'motsatt', 'reduser', 'demp', 'tilbake til', 'normal', 'settpunkt', 'bremser']], 1,
  'En regulering der en endring utløser en respons som motvirker endringen, slik at verdien går tilbake mot normalen.',
  'Eksempel: blodsukkeret stiger → insulin skilles ut → blodsukkeret faller.')
d(T, 'Grunnbegreper', 'positiv tilbakekobling', [['forsterk', 'oker', 'samme retning', 'mer', 'eskaler']], 1,
  'En regulering der en endring utløser en respons som forsterker endringen.',
  'Eksempel: rier ved fødsel (oksytocin) og blodkoagulasjon.')
d(T, 'Genetikk', 'et gen', [['dna'], ['protein', 'oppskrift', 'kode', 'egenskap', 'arvelig']], 2,
  'En bit av DNA som inneholder oppskriften (koden) på et protein.')
d(T, 'Genetikk', 'et allel', [['variant', 'utgave', 'versjon', 'form'], ['gen']], 2,
  'En variant av et gen. Vi har to alleler av hvert gen, ett fra mor og ett fra far.')
d(T, 'Genetikk', 'en mutasjon', [['endring', 'forandring', 'feil'], ['dna', 'arvestoff', 'gen', 'baserekkef', 'nukleotid']], 2,
  'En varig endring i DNA-et (baserekkefølgen).')
d(T, 'Genetikk', 'genotype', [['gen', 'alleler', 'arveanlegg', 'genetisk']], 1,
  'Hvilke gener/alleler et individ har (arveanleggene).', 'Fenotypen er egenskapene som faktisk vises.')
d(T, 'Genetikk', 'fenotype', [['egenskap', 'synlig', 'utseende', 'vises', 'kommer til uttrykk', 'observer']], 1,
  'De egenskapene som faktisk vises (kommer til uttrykk), et resultat av genotype og miljø.')
d(T, 'Genetikk', 'et kromosom', [['dna'], ['protein', 'pakket', 'tråd', 'kveilet', 'histon', 'struktur', 'samlet']], 2,
  'Et langt DNA-molekyl pakket sammen med proteiner. Mennesket har 46 (23 par).')

T = 'Cellebiologi'
d(T, 'Membrantransport', 'diffusjon', [['hoy', 'hoyere', 'mye', 'konsentrasjonsgradient', 'gradient'], ['lav', 'lavere', 'lite', 'gradient', 'utjevn'], ['passiv', 'uten energi', 'ikke energi', 'atp', 'gradient']], 2,
  'Passiv bevegelse av stoffer fra høy til lav konsentrasjon, uten bruk av energi.')
d(T, 'Membrantransport', 'aktiv transport', [['energi', 'atp'], ['mot', 'lav til hoy', 'fra lav', 'gradient', 'pumpe']], 2,
  'Transport av stoffer mot konsentrasjonsgradienten (fra lav til høy), som krever energi (ATP).',
  'Eksempel: Na⁺/K⁺-pumpen.')
d(T, 'Membrantransport', 'fasilitert diffusjon', [['protein', 'kanal', 'bærer', 'baerer', 'transport'], ['passiv', 'uten energi', 'ikke energi', 'hoy til lav', 'gradient']], 2,
  'Passiv transport gjennom membranen ved hjelp av et kanal- eller bærerprotein, med konsentrasjonsgradienten.',
  'Eksempel: glukose inn i cellene via GLUT-transportører.')
d(T, 'Membrantransport', 'eksocytose', [['ut', 'utskill', 'skille ut', 'frigj', 'slipp'], ['vesikkel', 'vesikler', 'blaere', 'membran', 'smelter']], 2,
  'Cellen skiller ut stoffer ved at vesikler smelter sammen med cellemembranen og tømmer innholdet ut.',
  'Eksempel: signalstoff i synapser og hormoner.')
d(T, 'Celledeling', 'mitose', [['deling', 'deler'], ['to', 'identisk', 'like', 'dattercell', 'samme', '46', 'diploid']], 2,
  'Celledeling som gir to genetisk like datterceller med 46 kromosomer.', 'Brukes til vekst og reparasjon.')
d(T, 'Celledeling', 'meiose', [['deling', 'deler', 'reduksjon'], ['kjonnscell', 'egg', 'saed', 'gamet', '23', 'halvt', 'halvparten', 'haploid']], 2,
  'Reduksjonsdeling som gir kjønnsceller med halvt kromosomtall (23).')
d(T, 'Organeller', 'en organelle', [['struktur', 'del', 'enhet', 'organ'], ['i cellen', 'celle', 'inni']], 2,
  'En avgrenset struktur inne i cellen med en bestemt oppgave, for eksempel mitokondrier eller ribosomer.')
d(T, 'Proteinsyntese', 'translasjon', [['mrna', 'rna'], ['protein', 'aminosyre'], ['ribosom', 'oversett', 'oversettes']], 2,
  'Oversettelse av mRNA til protein (en kjede av aminosyrer) på ribosomene.')
d(T, 'Vev', 'epitelvev', [['dekker', 'kler', 'overflate', 'hud', 'slimhinne', 'kjertel'], ['celler', 'lag', 'tett', 'cellelag']], 2,
  'Vev av tettliggende celler som dekker overflater og kler hulrom (hud, slimhinner) og danner kjertler.')

T = 'Energiomsetning'
d(T, 'Metabolisme', 'metabolisme', [['kjemisk', 'reaksjon', 'prosess', 'omsetning'], ['kropp', 'celle', 'oppbygg', 'nedbryt', 'anabol', 'katabol']], 2,
  'Summen av alle kjemiske reaksjoner i kroppen, både oppbyggende (anabolisme) og nedbrytende (katabolisme).')
d(T, 'Metabolisme', 'anabolisme', [['bygg', 'bygger opp', 'oppbygg', 'syntese', 'lage', 'lager'], ['energi', 'atp', 'store', 'molekyl', 'sma']], 2,
  'Oppbyggende prosesser der små molekyler settes sammen til store, og som krever energi.')
d(T, 'Metabolisme', 'ATP', [['energi'], ['adenosintrifosfat', 'molekyl', 'valuta', 'baerer', 'bærer', 'lagr', 'fosfat']], 2,
  'Adenosintrifosfat: cellens «energivaluta» som lagrer og overfører energi.')
d(T, 'Metabolisme', 'et enzym', [['protein'], ['katalys', 'fart', 'raskere', 'hastighet', 'akseler', 'reaksjon']], 2,
  'Et protein som virker som katalysator og øker farten på kjemiske reaksjoner uten å bli brukt opp.')
d(T, 'Metabolisme', 'glykolyse', [['glukose'], ['pyruvat', 'pyrodruesyre', 'laktat', 'melkesyre'], ['cytosol', 'cytoplasma', 'uten oksygen', 'anaerob', 'atp']], 2,
  'Nedbrytning av glukose til pyruvat i cytosol. Gir litt ATP og krever ikke oksygen.')
d(T, 'Metabolisme', 'glykogen', [['lager', 'lagring', 'lagret', 'lagringsform', 'oppbevar'], ['glukose', 'sukker', 'karbohydrat']], 2,
  'Lagringsformen for glukose, i lever og muskler.')

T = 'Nervesystemet'
d(T, 'Nervecellen', 'et aksjonspotensial', [['elektrisk', 'impuls', 'signal', 'spenning'], ['depolariser', 'na', 'natrium', 'akson', 'membran', 'alt eller intet', 'terskel']], 2,
  'En kortvarig elektrisk impuls der membranen depolariseres (Na⁺ strømmer inn), som ledes langs aksonet.',
  'Følger alt-eller-intet-prinsippet: utløses når terskelverdien nås.')
d(T, 'Nervecellen', 'hvilemembranpotensialet', [['spenning', 'potensial', 'ladning', '70', 'mv'], ['hvile', 'ikke stimul', 'negativ', 'innsiden', 'over membran']], 2,
  'Spenningsforskjellen over cellemembranen når cellen er i ro, ca. −70 mV (innsiden negativ).')
d(T, 'Nervecellen', 'en synapse', [['kontakt', 'overgang', 'kobling', 'forbindelse', 'mote', 'spalte'], ['nerve', 'celle', 'nevron', 'signal']], 2,
  'Kontaktstedet der en nervecelle overfører signal til en annen celle, oftest via signalstoff.')
d(T, 'Nervecellen', 'en signalsubstans (nevrotransmitter)', [['kjemisk', 'stoff', 'molekyl'], ['synaps', 'nerve', 'signal', 'overfor', 'reseptor']], 2,
  'Et kjemisk stoff som frigjøres i synapsen og overfører signalet til neste celle.', 'Eksempel: acetylkolin og noradrenalin.')
d(T, 'Nervecellen', 'myelin', [['isoler', 'fett', 'skjede', 'lag'], ['akson', 'raskere', 'fart', 'hastighet', 'ledning']], 2,
  'Et isolerende fettholdig lag rundt aksonet som gjør at impulsene ledes raskere.')
d(T, 'Refleks', 'en refleks', [['automatisk', 'ufrivillig', 'ubevisst', 'uten vilje', 'raskt', 'rask'], ['respons', 'reaksjon', 'svar', 'stimul']], 2,
  'En rask, automatisk (ufrivillig) reaksjon på et stimulus.', 'Går via en refleksbue, ofte bare gjennom ryggmargen.')
d(T, 'Autonome nervesystemet', 'det autonome nervesystemet', [['ufrivillig', 'ubevisst', 'ikke viljestyrt', 'automatisk', 'selvstyrt'], ['indre organ', 'organ', 'hjerte', 'kjertl', 'glatt muskulatur', 'sympati', 'parasympati']], 2,
  'Den delen av nervesystemet som styrer indre organer ubevisst (sympatikus og parasympatikus).')
d(T, 'Sentralnervesystemet', 'sentralnervesystemet (CNS)', [['hjern', 'storhjern'], ['ryggmarg']], 2,
  'Hjernen og ryggmargen.')

T = 'Sanser'
d(T, 'Sanser', 'en reseptor (sansecelle)', [['registrer', 'oppfang', 'fanger', 'reagerer', 'omdanner', 'kjenner'], ['stimul', 'påvirkning', 'pavirkning', 'signal', 'impuls']], 2,
  'En celle eller nerveende som registrerer et stimulus og omdanner det til nerveimpulser.')
d(T, 'Øyet', 'staver og tapper', [['sanseceller', 'reseptor', 'fotoreseptor', 'lys', 'celle'], ['netthinne', 'retina', 'farge', 'mørke', 'morke', 'skumring']], 2,
  'Lysfølsomme sanseceller i netthinnen. Stavene ser i svakt lys (svart-hvitt), tappene ser farger og detaljer.')
d(T, 'Øyet', 'den gule flekk (fovea)', [['skarpest', 'skarpt', 'skarpsyn', 'tydeligst'], ['tapper', 'netthinne', 'retina', 'sentralt']], 2,
  'Området i netthinnen med flest tapper, der vi ser skarpest.')
d(T, 'Øyet', 'den blinde flekk', [['synsnerv', 'nerve'], ['ingen', 'mangler', 'uten', 'ikke'], ['reseptor', 'sanseceller', 'staver', 'tapper', 'se', 'syn']], 2,
  'Stedet der synsnerven går ut av øyet. Her er det ingen staver eller tapper, så vi ser ingenting der.')
d(T, 'Øret', 'likevektsorganet', [['indre ore', 'buegang', 'vestibul', 'sekk'], ['balanse', 'likevekt', 'stilling', 'bevegelse', 'rotasjon']], 2,
  'Buegangene og hinnesekkene i det indre øret, som registrerer hodets stilling og bevegelser.')
d(T, 'Sanser', 'propriosepsjon (stillingssans)', [['stilling', 'posisjon', 'hvor', 'bevegelse', 'leddstilling'], ['kropp', 'ledd', 'muskel', 'sene', 'lemmer']], 2,
  'Sansen for hvor kroppsdelene er og hvordan de beveger seg, fra reseptorer i muskler, sener og ledd.')

T = 'Hormoner'
d(T, 'Hormoner', 'et hormon', [['signalstoff', 'stoff', 'budbringer', 'molekyl'], ['blod'], ['kjertel', 'endokrin', 'malcelle', 'målcelle', 'reseptor', 'annet sted']], 2,
  'Et signalstoff som skilles ut av en endokrin kjertel til blodet og virker på målceller et annet sted i kroppen.')
d(T, 'Hormoner', 'en endokrin kjertel', [['hormon'], ['blod', 'uten utforselsgang', 'ingen gang', 'direkte']], 2,
  'En kjertel uten utførselsgang som skiller ut hormoner direkte til blodet.', 'Eksokrine kjertler skiller ut sekret gjennom en gang, f.eks. svettekjertler.')
d(T, 'Hormoner', 'en eksokrin kjertel', [['gang', 'utforsel', 'kanal'], ['overflate', 'hulrom', 'tarm', 'hud', 'sekret', 'ut']], 2,
  'En kjertel som skiller ut sekret gjennom en utførselsgang til en overflate eller et hulrom.', 'Eksempel: svettekjertler, spyttkjertler.')
d(T, 'Hormoner', 'en målcelle', [['reseptor'], ['hormon']], 2,
  'En celle som har reseptor for et bestemt hormon og derfor påvirkes av det.')
d(T, 'Hormoner', 'insulinresistens', [['nedsatt', 'svekket', 'darlig', 'dårlig', 'mindre', 'reagerer ikke', 'ikke reagerer', 'ufolsom', 'resistent'], ['insulin']], 2,
  'At cellene reagerer dårligere på insulin, slik at blodsukkeret holder seg høyt.', 'Typisk ved diabetes type 2.')

T = 'Hjerte og sirkulasjon'
d(T, 'Hjertet', 'diastole', [['avslapp', 'slapper av', 'hvile', 'fylles', 'fylling'], ['hjerte', 'ventrik', 'kammer']], 2,
  'Fasen der hjertekamrene slapper av og fylles med blod.')
d(T, 'Hjertet', 'minuttvolum', [['blod'], ['minutt'], ['slagvolum', 'puls', 'hjertefrekvens', 'pumper', 'ventrik']], 2,
  'Mengden blod hjertet pumper ut per minutt (slagvolum × hjertefrekvens), ca. 5 liter i hvile.')
d(T, 'Hjertet', 'slagvolum', [['blod', 'mengde', 'volum'], ['slag', 'sammentrekning', 'hjerteslag', 'kontraksjon']], 2,
  'Mengden blod som hver ventrikkel pumper ut per hjerteslag, ca. 70 ml i hvile.')
d(T, 'Blodtrykk', 'blodtrykk', [['trykk', 'kraft'], ['blodar', 'arterie', 'kar', 'vegg']], 2,
  'Trykket blodet utøver mot veggene i blodårene (arteriene).', 'Oppgis som systolisk/diastolisk, f.eks. 120/80 mmHg.')
d(T, 'Kretsløp', 'det lille kretsløpet (lungekretsløpet)', [['hoyre', 'høyre'], ['lunge'], ['venstre', 'oksygen']], 2,
  'Blodets vei fra høyre ventrikkel til lungene og tilbake til venstre atrium, der blodet tar opp oksygen.')
d(T, 'Blodårer', 'en arterie', [['blodar', 'kar', 'åre', 'are'], ['fra hjertet', 'bort fra hjertet', 'ut fra hjertet', 'fra hjerte']], 2,
  'En blodåre som fører blod bort fra hjertet.', 'Ikke alltid oksygenrikt: lungearterien har oksygenfattig blod.')
d(T, 'Blodårer', 'en vene', [['blodar', 'kar', 'åre', 'are'], ['til hjertet', 'mot hjertet', 'inn til hjertet', 'tilbake']], 2,
  'En blodåre som fører blod tilbake til hjertet.')
d(T, 'Blodårer', 'et ødem', [['væske', 'vaeske', 'vann'], ['vev', 'opphop', 'hevelse', 'samling', 'interstiti', 'utenfor']], 2,
  'Opphopning av væske i vevet (hevelse).')

T = 'Blod og immunologi'
d(T, 'Blodet', 'plasma', [['væske', 'vaeske', 'flytende', 'vann'], ['blod', 'uten celler', 'celler fjernet', 'gul']], 2,
  'Den flytende delen av blodet (uten blodceller), som består mest av vann med proteiner, salter og næringsstoffer.')
d(T, 'Blodet', 'hematokrit', [['andel', 'prosent', 'del', 'volum'], ['erytrocytt', 'rode blodcell', 'røde blodcell', 'blodcell']], 2,
  'Andelen av blodvolumet som består av røde blodceller, ca. 40–45 %.')
d(T, 'Blodet', 'hemostase', [['stans', 'stopp', 'stoppe', 'stanse'], ['blod', 'bloding', 'blødning']], 2,
  'Kroppens stans av blødning: karsammentrekning, trombocyttplugg og koagulasjon.')
d(T, 'Blodet', 'anemi', [['lav', 'lite', 'for lite', 'mangel', 'redusert', 'nedsatt'], ['hemoglobin', 'hb', 'erytrocytt', 'rode', 'røde', 'blodprosent']], 2,
  'For lite hemoglobin (eller røde blodceller) i blodet, slik at blodet frakter mindre oksygen.',
  'Vanligste årsak er jernmangel, ofte på grunn av blodtap (f.eks. menstruasjon eller blødning i tarmen). Andre årsaker: mangel på vitamin B12 eller folat (f.eks. pernisiøs anemi ved for lite intrinsic factor), akutt eller langvarig blodtap, hemolyse (de røde blodcellene brytes ned for fort) og nyresvikt (for lite erytropoietin).')
d(T, 'Immunforsvaret', 'et antistoff', [['protein', 'immunglobulin', 'molekyl'], ['antigen', 'binder', 'gjenkjenn'], ['plasmacell', 'b celle', 'b lymf']], 2,
  'Et protein (immunglobulin) laget av plasmaceller som binder seg spesifikt til et antigen.')
d(T, 'Immunforsvaret', 'inflammasjon (betennelse)', [['reaksjon', 'respons', 'forsvar', 'immun'], ['skade', 'infeksjon', 'vev', 'allergi', 'fjerne', 'fremmed', 'tilhel', 'repar', 'rodme', 'rødme', 'hevelse', 'varme', 'smerte']], 2,
  'Inflammasjon er en nyttig (men iblant overdreven) immunreaksjon som oppstår ved blant annet infeksjoner, vevsskader og allergiske reaksjoner. Inflammasjon fjerner fremmede organismer og dødt eller skadet vev. Overordnet mål ved inflammasjon er tilheling og reparasjon.')
d(T, 'Immunforsvaret', 'en vaksine', [['svekket', 'drept', 'dod', 'død', 'ufarlig', 'del av', 'antigen', 'mrna'], ['immunrespons', 'hukommelse', 'immun', 'antistoff', 'beskytt']], 2,
  'Ufarlige mikrober eller deler av dem (antigener) som gir en immunrespons og hukommelsesceller uten at man blir syk.')
d(T, 'Immunforsvaret', 'en allergi', [['overreaksjon', 'overfolsom', 'overdreven', 'for kraftig', 'kraftig'], ['ufarlig', 'allergen', 'pollen', 'stoff', 'ige', 'histamin', 'immun']], 2,
  'En overdreven reaksjon fra immunforsvaret mot et ufarlig stoff (allergen), ofte via IgE og histamin.')

T = 'Respirasjon'
d(T, 'Gassutveksling', 'partialtrykk', [['trykk'], ['en gass', 'enkelt gass', 'hver gass', 'gassblanding', 'del av', 'andel']], 2,
  'Trykket fra én gass i en gassblanding (f.eks. PO₂). Gasser diffunderer fra høyt til lavt partialtrykk.')
d(T, 'Lungene', 'surfaktant', [['overflatespenning', 'overflate'], ['alveol', 'lungeblaere', 'faller sammen', 'kollaps', 'klapper']], 2,
  'Et stoff som kler alveolene innvendig og senker overflatespenningen, slik at alveolene ikke faller sammen.')
d(T, 'Lungevolumer', 'vitalkapasitet', [['maksimal', 'storst', 'størst', 'mest mulig', 'dypest', 'maks'], ['inn', 'ut', 'pust']], 2,
  'Største luftvolum man kan puste ut etter en maksimal innånding, ca. 4–5 liter.')
d(T, 'Lungevolumer', 'residualvolum', [['igjen', 'rest', 'blir igjen', 'gjenværende', 'gjenvaerende'], ['lunge', 'utanding', 'utånding', 'maksimal', 'etter']], 2,
  'Luften som alltid blir igjen i lungene etter en maksimal utånding, ca. 1–1,5 liter.')
d(T, 'Lungevolumer', 'dødrom', [['luft', 'volum'], ['ikke', 'ingen'], ['gassutveksling', 'utveksling', 'alveol', 'luftveier', 'ror']], 2,
  'Luft i luftveiene som ikke deltar i gassutvekslingen (ca. 150 ml).', 'Dette omfatter den ledende sonen fra nese/munn, svelg og luftrør (trachea) ned til de terminale bronkiolene. Veggene her er for tykke til at oksygen og karbondioksid kan passere over i blodet. Det er først når luften når de respiratoriske bronkiolene og lungeblærene (alveolene), at veggene er tynne nok til at gassutveksling kan skje.')
d(T, 'Ventilasjon', 'hyperventilering', [['mer', 'økt', 'for mye', 'raskere', 'dyp', 'større', 'over'], ['ventil', 'pust', 'puste', 'respirasjon', 'co2', 'karbondioksid']], 2,
  'Ventilasjonen er større enn kroppens behov, så det blåses ut mer CO₂ enn kroppen lager. pCO₂ i blodet synker.', 'Gir respiratorisk alkalose (pH stiger). Læringsutbyttet: «beskrive hva som menes med hyperventilering og hypoventilering».')
d(T, 'Ventilasjon', 'hypoventilering', [['mindre', 'redusert', 'for lite', 'saktere', 'grunn', 'nedsatt', 'under'], ['ventil', 'pust', 'puste', 'respirasjon', 'co2', 'karbondioksid']], 2,
  'Ventilasjonen er mindre enn kroppens behov, så det blåses ut for lite CO₂. pCO₂ i blodet stiger.', 'Gir respiratorisk acidose (pH synker).')

T = 'Nyrer'
d(T, 'Urinproduksjon', 'filtrasjon (i nyrene)', [['glomerul'], ['bowman', 'trykk', 'presses', 'plasma', 'primaerurin', 'preurin', 'raurin']], 2,
  'Plasma presses av blodtrykket fra glomerulus over i Bowmans rom, og danner primærurin.')
d(T, 'Urinproduksjon', 'reabsorpsjon', [['tilbake', 'tas opp', 'gjenoppt'], ['blod', 'tubul', 'nyttestoff', 'vann']], 2,
  'Transport av stoffer fra tubulusvæsken tilbake til blodet.')
d(T, 'Urinproduksjon', 'sekresjon (i nyrene)', [['fra blod', 'blodet'], ['tubul', 'urin'], ['aktiv', 'skilles ut', 'utskill', 'h+', 'k+', 'hydrogen', 'kalium', 'legemid']], 2,
  'Aktiv transport av stoffer (f.eks. H⁺, K⁺, legemidler) fra blodet inn i tubuli.')
d(T, 'Nefronet', 'et nefron', [['funksjon', 'enhet', 'minste'], ['nyre', 'urin']], 2,
  'Nyrens minste funksjonelle enhet, der urinen dannes. Hver nyre har ca. 1 million.')
d(T, 'Nyrer', 'diurese', [['urin', 'urinproduksjon', 'urinmengde'], ['mengde', 'produksjon', 'volum', 'døgn', 'dogn', 'oker', 'økt']], 1,
  'Urinproduksjonen (urinmengden). Økt diurese betyr økt urinproduksjon.')

T = 'Væske og syre-base'
d(T, 'Væske', 'osmolaritet', [['konsentrasjon', 'mengde', 'antall'], ['opploste', 'oppløste', 'partikler', 'stoffer', 'osmotisk']], 2,
  'Konsentrasjonen av oppløste partikler i en væske.')
d(T, 'Væske', 'ekstracellulærvæske', [['utenfor', 'utenpå'], ['celle']], 2,
  'Væsken utenfor cellene: plasma og vevsvæske (interstitiell væske).')
d(T, 'Syre-base', 'en buffer', [['motvirk', 'demp', 'hindrer', 'binder', 'tar opp', 'stabil', 'jevn'], ['ph', 'h+', 'hydrogen', 'syre', 'base']], 2,
  'Et stoff som binder eller frigjør H⁺ og dermed motvirker endringer i pH.')
d(T, 'Syre-base', 'acidose', [['lav', 'sur', 'surt', 'for surt', 'under'], ['ph', '7 35', '7,35', 'blod']], 2,
  'For lav pH i blodet (under 7,35).')
d(T, 'Syre-base', 'pH', [['mål', 'mal', 'uttrykk', 'maal'], ['sur', 'h+', 'hydrogen', 'basisk']], 2,
  'Et mål på hvor surt eller basisk noe er (konsentrasjonen av H⁺). Lav pH = surt.')

T = 'Fordøyelse'
d(T, 'Fordøyelse', 'fordøyelse', [['nedbryt', 'bryte ned', 'spalt', 'brytes'], ['mat', 'næring', 'naering', 'molekyl', 'stoff']], 2,
  'Nedbrytning av maten til små molekyler som kan tas opp i blodet.')
d(T, 'Fordøyelse', 'absorpsjon (i tarmen)', [['opptak', 'tas opp', 'tar opp', 'overgang'], ['blod', 'lymfe', 'tarm', 'naering', 'næring']], 2,
  'Opptak av næringsstoffer fra tarmen til blodet eller lymfen.')
d(T, 'Tynntarmen', 'tarmtotter (villi)', [['utposning', 'folder', 'fingerformet', 'fremspring', 'utskudd', 'utvekst'], ['overflate', 'flate', 'absorp', 'opptak']], 2,
  'Små fingerformede utposninger i tynntarmens slimhinne som gir stor overflate for opptak.')
d(T, 'Leveren', 'galle', [['lever', 'galleblaere'], ['fett'], ['emulg', 'sma draper', 'små dråper', 'fordeler']], 2,
  'Væske fra leveren som emulgerer fettet (deler det i små dråper) slik at lipase virker bedre.')
d(T, 'Magesekken', 'pepsin', [['enzym'], ['protein'], ['mage', 'ventrik']], 2,
  'Et enzym i magesekken som starter nedbrytningen av proteiner.')
d(T, 'Fordøyelse', 'kymus', [['mat', 'grot', 'grøt', 'blanding', 'masse'], ['mage', 'magesaft', 'ventrik']], 2,
  'Den grøtaktige blandingen av mat og magesaft som går fra magesekken til tolvfingertarmen.')

T = 'Hud og temperatur'
d(T, 'Huden', 'epidermis (overhuden)', [['ytterst', 'ytre', 'overhud', 'ovre', 'øverste', 'overste'], ['hud', 'lag', 'epitel', 'flerlaget']], 2,
  'Det ytterste laget av huden, av flerlaget plateepitel uten blodårer.')
d(T, 'Huden', 'keratin', [['protein'], ['hud', 'hår', 'har', 'negl', 'horn', 'beskytt', 'vanntett']], 2,
  'Et seigt protein i hudens ytterste lag, hår og negler som gjør huden sterk og vannavvisende.')
d(T, 'Huden', 'melanin', [['pigment', 'farge', 'fargestoff'], ['uv', 'sol', 'beskytt', 'hud', 'melanocytt']], 2,
  'Et brunt pigment fra melanocyttene som gir hudfarge og beskytter mot UV-stråling.')
d(T, 'Temperatur', 'feber', [['forhoyet', 'forhøyet', 'høy', 'hoy', 'okt', 'økt'], ['temperatur', 'settpunkt', 'kroppstemperatur'], ['hypotalam', 'pyrogen', 'infeksjon', 'satt opp', 'oppjust']], 2,
  'Forhøyet kroppstemperatur fordi settpunktet i hypotalamus er justert opp (f.eks. av pyrogener ved infeksjon).')
d(T, 'Temperatur', 'hypotermi', [['lav', 'for lav', 'nedkjol', 'nedkjøl', 'under'], ['kroppstemperatur', 'temperatur', '35']], 2,
  'For lav kroppstemperatur (under 35 °C).')

T = 'Muskel og skjelett'
d(T, 'Muskler', 'en antagonist (muskel)', [['motsatt', 'motvirk', 'mot hverandre', 'motsatte'], ['muskel', 'bevegelse', 'ledd']], 2,
  'En muskel som har motsatt virkning av en annen i samme ledd, f.eks. biceps og triceps.')
d(T, 'Muskler', 'en sene', [['bindevev', 'stramt', 'fiber', 'kollagen'], ['muskel'], ['knokkel', 'bein', 'skjelett']], 2,
  'Stramt bindevev som fester muskelen til knokkelen.')
d(T, 'Ledd', 'et ligament (leddbånd)', [['bindevev', 'bånd', 'band', 'stramt'], ['knokkel', 'knokler', 'bein', 'ledd', 'stabil']], 2,
  'Et bånd av stramt bindevev som binder knokler sammen og stabiliserer leddet.')
d(T, 'Skjelettet', 'osteoporose', [['beinmasse', 'bentetthet', 'beintetthet', 'beinvev', 'kalk', 'skjør', 'skjor', 'porøs', 'poros'], ['redusert', 'lav', 'tap', 'mindre', 'tynn', 'svak', 'skjør', 'skjor', 'brudd']], 2,
  'Beinskjørhet: redusert beinmasse slik at knoklene blir svake og lettere brekker.')
d(T, 'Skjelettet', 'osteoblaster og osteoklaster', [['bygg', 'danner', 'lager', 'oppbygg', 'nytt'], ['bryt', 'nedbryt', 'resorb', 'fjern']], 2,
  'Osteoblaster bygger opp nytt beinvev. Osteoklaster bryter ned beinvev.')
d(T, 'Muskler', 'en sarkomer', [['enhet', 'minste', 'del'], ['muskel', 'aktin', 'myosin', 'kontraksjon', 'z']], 2,
  'Den minste kontraktile enheten i muskelfiberen, mellom to Z-skiver, med aktin og myosin.')
d(T, 'Bevegelser', 'ekstensjon', [['strekk', 'rette', 'retter', 'større vinkel', 'storre vinkel', 'okes', 'øker']], 1,
  'Strekk i et ledd, slik at vinkelen blir større.')

T = 'Forplantning'
d(T, 'Forplantning', 'befruktning', [['egg', 'eggcelle'], ['saed', 'sæd', 'spermie'], ['smelter', 'sammen', 'forenes', 'trenger inn', 'zygote']], 3,
  'Når en sædcelle smelter sammen med eggcellen og danner en zygote (befruktet egg).', 'Skjer vanligvis i egglederen.')
d(T, 'Forplantning', 'ovulasjon', [['eggl', 'egg', 'eggcelle'], ['frigj', 'slipp', 'løsner', 'losner', 'ut av', 'brister', 'eggstokk']], 2,
  'Eggløsning: follikkelen brister og eggcellen frigjøres fra eggstokken.')
d(T, 'Forplantning', 'det gule legemet (corpus luteum)', [['follikkel', 'rester', 'igjen etter'], ['progesteron']], 2,
  'Det som blir igjen av follikkelen etter eggløsningen. Det lager progesteron.')
d(T, 'Forplantning', 'menstruasjon', [['blod', 'bloding', 'blødning', 'avstot', 'avstøt', 'stotes', 'støtes'], ['endometri', 'slimhinne', 'livmor']], 2,
  'Blødning der livmorslimhinnen (endometriet) støtes av når det ikke har skjedd befruktning.')
d(T, 'Forplantning', 'morkaken (placenta)', [['mor', 'moren'], ['foster'], ['utveksling', 'naering', 'næring', 'oksygen', 'avfall', 'hormon']], 2,
  'Organet der stoffer utveksles mellom mors og fosterets blod (næring, oksygen, avfall). Lager også hormoner.')

open('site/quizdef.js', 'w').write('/* Generert av defq.py: definisjonsspørsmål til Skriv svaret */\nwindow.QZ.push(...' + json.dumps(D, ensure_ascii=False, indent=0) + ');\n')
from collections import Counter
print(len(D), Counter(x['t'] for x in D))
