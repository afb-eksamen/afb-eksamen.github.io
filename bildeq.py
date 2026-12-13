# Lager site/quizbilde.js: Skriv svaret-spørsmål med figur, lagt inn i de vanlige temaene.
import json

F = []
def fig(img, t, s, navn, src, items):
    F.append(dict(img='img/eks_' + img + '.jpg', t=t, s=s, navn=navn, src=src, items=items))

# (nummer, fasit, godkjente svar, forklaring, [svar som gjør det feil])
fig('celle', 'Cellebiologi', 'Cellen', 'cellen', 'NOKUT apr. 2022', [
 (1, 'Golgiapparatet', ['golgi'], 'Pakker, sorterer og sender ut proteiner i vesikler.'),
 (2, 'Ribosomer', ['ribosom'], 'Her skjer translasjonen: mRNA leses av tre og tre baser (kodoner), og tRNA kommer med riktig aminosyre til hvert kodon. Aminosyrene kobles sammen til en aminosyrekjede (protein).'),
 (3, 'DNA i cellekjernen', ['dna', 'kjerne', 'nukleus', 'kromatin', 'arvestoff'], 'Kjernen inneholder arvestoffet. Transkripsjonen skjer her.'),
 (4, 'Cellemembranen', ['cellemembran', 'plasmamembran', 'membran'], 'Dobbelt lag av fosfolipider som skiller cellen fra omgivelsene og styrer transporten inn og ut.'),
 (5, 'Lysosom', ['lysosom'], 'Inneholder fordøyelsesenzymer som bryter ned slitte celledeler og opptatt materiale.'),
 (6, 'Cytosol', ['cytosol', 'cytoplasma'], 'Væsken i cellen. Her skjer glykolysen.'),
 (7, 'Mitokondrie', ['mitokond'], 'Her skjer den aerobe metabolismen (sitronsyresyklus og elektrontransportkjede) som lager mest ATP.'),
])
fig('nervecelle_des16', 'Nervesystemet', 'Nervecellen', 'nervecellen', 'NOKUT des. 2016', [
 (1, 'Dendritt', ['dendritt'], 'Tar imot signaler fra andre nerveceller og leder dem mot cellekroppen.'),
 (2, 'Cellekropp (soma)', ['cellekropp', 'soma'], 'Inneholder kjernen og lager proteiner. Signalene summeres her.'),
 (3, 'Akson', ['akson', 'nervetråd', 'neuritt'], 'Leder aksjonspotensialet bort fra cellekroppen.', ['terminal', 'nerveende', 'synaps']),
 (4, 'Aksonterminal / nerveende (synapseknapp)', ['terminal', 'nerveende', 'synapse', 'endeknapp', 'endeknopp'], 'Her frigjøres signalsubstans til neste celle.'),
])
fig('hjerne_aug17', 'Nervesystemet', 'Storhjernen', 'hjernen', 'NOKUT aug. 2017', [
 (1, 'Motorisk bark (gyrus precentralis)', ['motorisk', 'precentral', 'presentral'], 'Sender signaler til viljestyrte muskler.', ['sensorisk']),
 (2, 'Brocas område', ['broca'], 'Taleproduksjon (motorisk talesenter).'),
 (3, 'Hørselsbarken', ['horsel', 'auditiv'], 'Tar imot og tolker lyd. Ligger i tinninglappen.'),
 (4, 'Sensorisk bark (gyrus postcentralis)', ['sensorisk', 'somatosensorisk', 'postcentral', 'kroppsfolelse'], 'Tar imot følelse fra huden og kroppen.', ['motorisk']),
 (5, 'Wernickes område', ['wernicke'], 'Forståelse av språk (sensorisk talesenter).'),
 (6, 'Synsbarken', ['syn', 'visuell', 'occipital'], 'Tolker synsinntrykk. Ligger i bakhodelappen.'),
 (7, 'Lillehjernen (cerebellum)', ['lillehjern', 'cerebellum'], 'Koordinerer bevegelser og balanse.'),
 (8, 'Ryggmargen / hjernestammen', ['ryggmarg', 'medulla', 'hjernestamme', 'forlengede marg'], 'Forbinder hjernen med resten av kroppen.'),
])
fig('ore_apr18', 'Sanser', 'Øret', 'øret', 'NOKUT apr. 2018', [
 (1, 'Ytre øregang', ['oregang', 'meatus', 'ytre ore'], 'Leder lydbølgene inn til trommehinnen.'),
 (2, 'Trommehinnen', ['trommehinne', 'membrana tympani', 'tympan'], 'Settes i svingninger av lyden og overfører dem til øreknoklene.'),
 (3, 'Hammeren (malleus)', ['hammer', 'malleus'], 'Første øreknokkel, festet til trommehinnen.'),
 (4, 'Ambolten / stigbøylen (øreknoklene)', ['ambolt', 'incus', 'stigboyle', 'stapes', 'oreknokl'], 'Overfører og forsterker svingningene til det ovale vinduet.'),
 (5, 'Hørsels- og likevektsnerven (n. vestibulocochlearis)', ['vestibulocochlear', 'horselsnerv', 'horsels og likevekt', 'nerve'], 'Den 8. hjernenerven. Leder signaler fra sneglehuset og likevektsorganet til hjernen.'),
 (6, 'Sneglehuset (cochlea)', ['snegle', 'cochlea', 'koklea'], 'Inneholder hårcellene som omdanner lyd til nerveimpulser.', ['nerve', 'vestibulo']),
])
fig('oye_des16', 'Sanser', 'Øyet', 'øyet', 'NOKUT des. 2016', [
 (1, 'Hornhinnen (cornea)', ['hornhinne', 'cornea', 'kornea'], 'Klar, krum hinne foran som bryter lyset mest.'),
 (2, 'Linsen', ['linse', 'lens'], 'Finjusterer lysbrytningen (akkommodasjon).'),
 (3, 'Glasslegemet (corpus vitreum)', ['glasslegeme', 'vitreum', 'glasslegem'], 'Geléaktig masse som fyller øyeeplet og holder formen.'),
 (4, 'Senehinnen (sclera)', ['senehinne', 'sclera', 'sklera'], 'Den hvite, faste ytterste hinnen.'),
 (5, 'Netthinnen (retina)', ['netthinne', 'retina'], 'Har staver og tapper som omdanner lys til nerveimpulser.'),
 (6, 'Synsnerven (n. opticus)', ['synsnerv', 'opticus', 'optikus'], 'Leder signalene fra netthinnen til hjernen.'),
])
fig('luft_apr26', 'Respirasjon', 'Luftveiene', 'luftveiene', 'NOKUT apr. 2026', [
 (1, 'Pannebihulen (sinus frontalis)', ['sinus frontalis', 'pannebihule', 'bihule', 'sinus'], 'Luftfylt hulrom i pannebeinet.'),
 (2, 'Nesehulen (cavum nasi)', ['nesehule', 'cavum nasi', 'nese'], 'Varmer, fukter og renser lufta.'),
 (3, 'Svelget (pharynx)', ['svelg', 'pharynx', 'farynx'], 'Felles vei for luft og mat.'),
 (4, 'Strupelokket (epiglottis)', ['strupelokk', 'epiglottis'], 'Lukker inngangen til strupehodet når vi svelger.'),
 (5, 'Luftrøret (trachea)', ['luftror', 'trachea', 'trakea'], 'Holdes åpent av bruskringer og leder luft ned til bronkiene.'),
 (6, 'Høyre hovedbronkie', ['hovedbronk', 'bronk'], 'Høyre hovedbronkie er kortere, bredere og mer loddrett enn venstre.', ['venstre']),
 (7, 'Bronkie', ['bronk'], 'Forgreiner seg videre til bronkioler og alveoler.'),
 (8, 'Pleura / pleurahulen', ['pleura', 'brysthinne', 'lungehinne'], 'Tynn hinne med litt væske som får lungene til å følge brystveggen.'),
])
fig('hjerte_apr17', 'Hjerte og sirkulasjon', 'Hjertet', 'hjertet', 'NOKUT apr. 2017', [
 (1, 'Øvre hulvene (v. cava superior)', ['ovre hulven', 'cava superior', 'vena cava sup', 'overste hulven'], 'Fører oksygenfattig blod fra hode og armer til høyre atrium.', ['nedre', 'inferior']),
 (2, 'Nedre hulvene (v. cava inferior)', ['nedre hulven', 'cava inferior', 'vena cava inf'], 'Fører oksygenfattig blod fra underkroppen til høyre atrium.', ['ovre', 'superior']),
 (3, 'Lungearterien (truncus pulmonalis)', ['lungearteri', 'truncus pulmonalis', 'arteria pulmonalis', 'pulmonalarteri'], 'Fører oksygenfattig blod fra høyre ventrikkel til lungene.', ['vene', 'klaff']),
 (4, 'Aorta', ['aorta'], 'Fører oksygenrikt blod fra venstre ventrikkel ut i kroppen.', ['klaff']),
 (5, 'Lungevenene (vv. pulmonales)', ['lungeven', 'venae pulmonales', 'vena pulmonalis', 'pulmonalven'], 'Fører oksygenrikt blod fra lungene til venstre atrium.', ['arteri', 'klaff', 'truncus']),
 (6, 'Skilleveggen mellom ventriklene (septum)', ['septum', 'skillevegg'], 'Skiller høyre og venstre side av hjertet.'),
 (7, 'Pulmonalklaffen', ['pulmonalklaff', 'pulmonal klaff'], 'Hindrer at blod strømmer tilbake fra lungearterien til høyre ventrikkel.', ['aorta']),
 (8, 'Aortaklaffen', ['aortaklaff'], 'Hindrer at blod strømmer tilbake fra aorta til venstre ventrikkel.', ['pulmonal']),
 (9, 'Venstre ventrikkel', ['venstre ventrik', 'venstre hjertekammer', 'venstre kammer'], 'Har tykkest vegg fordi den pumper blodet ut i hele kroppen.', ['hoyre']),
 (10, 'Høyre atrium', ['hoyre atri', 'hoyre forkammer', 'hoyre forgard'], 'Tar imot oksygenfattig blod fra hulvenene.', ['venstre']),
])
fig('ledning_apr23', 'Hjerte og sirkulasjon', 'Ledningssystemet', 'hjertets ledningssystem', 'NOKUT apr. 2023', [
 (1, 'Sinusknuten', ['sinus'], 'Hjertets naturlige pacemaker. Her starter impulsen.'),
 (2, 'AV-knuten', ['av knut', 'atrioventrikul', 'av noden'], 'Forsinker impulsen litt, så atriene rekker å tømme seg før ventriklene trekker seg sammen.'),
 (3, 'His-bunten', ['his'], 'Leder impulsen fra AV-knuten ned i skilleveggen.'),
 (4, 'Purkinjefibre', ['purkinje'], 'Sprer impulsen raskt ut i ventrikkelmuskulaturen.'),
 (5, 'Høyre og venstre ledningsgren (Tawaras grener)', ['ledningsgren', 'tawara', 'grener', 'bunt grener', 'grenene'], 'Leder impulsen nedover på hver side av skilleveggen.'),
])
fig('arterier_des25', 'Hjerte og sirkulasjon', 'Blodårer: arterier', 'arteriene (skriv latinsk navn)', 'NOKUT des. 2025', [
 (1, 'A. iliaca communis', ['iliaca'], 'Felles hoftearterie. Aorta deler seg i to slike i bekkenet.'),
 (2, 'A. brachialis', ['brachialis', 'brakialis'], 'Overarmsarterien. Her måler vi blodtrykket.'),
 (3, 'A. carotis communis', ['carotis', 'karotis'], 'Halspulsåren. Forsyner hodet og hjernen.'),
 (4, 'A. femoralis', ['femoralis'], 'Lårarterien. Fortsettelsen av a. iliaca externa.'),
])
fig('nyre_apr17', 'Nyrer', 'Nyren', 'nyren', 'NOKUT apr. 2017', [
 (1, 'Nyrebarken (cortex)', ['nyrebark', 'cortex', 'korteks', 'bark'], 'Ytre del av nyren. Her ligger glomeruli.', ['marg', 'medulla', 'bekken', 'pelvis']),
 (2, 'Nyremargen (medulla, nyrepyramide)', ['nyremarg', 'medulla', 'pyramide', 'marg'], 'Indre del med Henles sløyfer og samlerør.', ['bark', 'cortex']),
 (3, 'Nyrearterien (a. renalis)', ['nyrearteri', 'arteria renalis', 'a renalis', 'renalis arteri'], 'Fører oksygenrikt blod fra aorta til nyren.', ['ven', 'nyreven', 'vena']),
 (4, 'Nyrevenen (v. renalis)', ['nyreven', 'vena renalis', 'v renalis'], 'Fører blodet fra nyren til nedre hulvene.', ['arteri', 'bekken', 'pelvis']),
 (5, 'Nyrebekkenet (pelvis renalis)', ['nyrebekken', 'pelvis renalis', 'pelvis'], 'Samler urinen fra nyrekalkene.', ['bark', 'cortex', 'ven', 'vena', 'nyreven']),
 (6, 'Urinlederen (ureter)', ['urinleder', 'ureter'], 'Fører urinen ned til urinblæren.', ['urethra', 'urinror']),
])
fig('urin_apr26', 'Nyrer', 'Urinveiene', 'urinveiene', 'NOKUT apr. 2026', [
 (1, 'Nyre (ren)', ['nyre', 'ren'], 'Lager urin ved filtrasjon, reabsorpsjon og sekresjon.'),
 (2, 'Urinleder (ureter)', ['urinleder', 'ureter'], 'Fører urinen fra nyrebekkenet til blæren med peristaltikk.', ['urethra', 'urinror']),
 (3, 'Urinblære (vesica urinaria)', ['urinblaere', 'blaere', 'vesica'], 'Lagrer urinen til vi tisser.'),
 (4, 'Urinrør (urethra)', ['urinror', 'urethra', 'uretra'], 'Fører urinen ut av kroppen.', ['ureter', 'urinleder']),
])
fig('nefron', 'Nyrer', 'Nefronet', 'nefronet', 'NOKUT aug. 2017–2019', [
 (1, 'Arteriol (afferent / efferent)', ['arteriol'], 'Afferent arteriol fører blod inn til glomerulus, efferent arteriol fører det ut.'),
 (2, 'Proksimale tubulus', ['proksimal', 'proximal'], 'Tar tilbake det meste av vann, salter, all glukose og aminosyrer.', ['distal']),
 (3, 'Arteriol (afferent / efferent)', ['arteriol'], 'Afferent arteriol fører blod inn til glomerulus, efferent arteriol fører det ut.'),
 (4, 'Henles sløyfe', ['henle'], 'Lager høy osmolaritet i nyremargen, slik at urinen kan konsentreres.'),
 (5, 'Bowmans kapsel', ['bowman'], 'Omgir glomerulus og samler opp filtratet (primærurin).'),
 (6, 'Glomerulus', ['glomerul', 'kapillarnoste'], 'Kapillærnøste der blodet filtreres over til Bowmans rom.'),
 (7, 'Distale tubulus', ['distal'], 'Finjusterer Na⁺ og K⁺ (aldosteron) og vann (ADH).', ['proksimal']),
 (8, 'Samlerør', ['samleror', 'samlerør'], 'Samler urin fra mange nefroner. ADH styrer hvor mye vann som tas tilbake.'),
])
fig('fordoy_aug20', 'Fordøyelse', 'Fordøyelsessystemet', 'fordøyelsessystemet', 'NOKUT aug. 2020', [
 (1, 'Spiserøret (øsofagus)', ['spiseror', 'osofagus', 'oesophagus', 'esophagus', 'osophagus'], 'Frakter maten ned til magesekken med peristaltikk.'),
 (2, 'Leveren (hepar)', ['lever', 'hepar'], 'Lager galle, lagrer glykogen og omdanner næringsstoffer og legemidler.'),
 (3, 'Magesekken (ventrikkelen)', ['magesekk', 'ventrik', 'gaster', 'mage'], 'Blander maten med saltsyre og pepsin.'),
 (4, 'Galleblæren', ['galleblaere', 'vesica fellea'], 'Lagrer og konsentrerer gallen.'),
 (5, 'Bukspyttkjertelen (pankreas)', ['bukspytt', 'pankreas', 'pancreas'], 'Lager fordøyelsesenzymer og bikarbonat, og hormonene insulin og glukagon.'),
 (6, 'Tolvfingertarmen (duodenum)', ['tolvfinger', 'duodenum'], 'Første del av tynntarmen. Her kommer galle og bukspytt inn.'),
 (7, 'Colon ascendens (tykktarmen)', ['ascendens', 'tykktarm', 'colon', 'kolon'], 'Den oppadstigende delen av tykktarmen på høyre side.', ['transvers', 'descendens', 'sigmoid']),
 (8, 'Appendix (blindtarmsvedhenget)', ['appendix', 'appendiks', 'blindtarmsvedheng', 'blindtarm'], 'Lite vedheng på blindtarmen med lymfatisk vev.'),
 (9, 'Endetarmen (rektum)', ['endetarm', 'rektum', 'rectum'], 'Lagrer avføringen før tømming.'),
])
fig('tann', 'Fordøyelse', 'Tennene', 'tannen', 'NOKUT aug. 2019', [
 (1, 'Emalje', ['emalje', 'tannemalje'], 'Kroppens hardeste stoff. Dekker kronen.'),
 (2, 'Tannmarg (pulpa)', ['pulpa', 'tannmarg', 'marg'], 'Bløtvev med blodårer og nerver.'),
 (3, 'Tannkjøtt (gingiva)', ['tannkjott', 'gingiva'], 'Slimhinnen som omgir tannhalsen.'),
 (4, 'Dentin (tannbein)', ['dentin', 'tannbein'], 'Hovedmassen i tannen, under emaljen.'),
])
fig('tykktarm', 'Fordøyelse', 'Tykktarmen', 'tykktarmen', 'NOKUT des. 2018', [
 (1, 'Blindtarmen (cøkum)', ['blindtarm', 'cokum', 'caecum', 'cecum'], 'Første del av tykktarmen, nede til høyre.', ['vedheng', 'appendix']),
 (2, 'Blindtarmsvedhenget (appendix)', ['appendix', 'appendiks', 'vedheng'], 'Lite vedheng med lymfatisk vev.'),
 (3, 'Colon ascendens', ['ascendens'], 'Går oppover på høyre side.', ['descendens']),
 (4, 'Colon transversum', ['transvers'], 'Går på tvers fra høyre til venstre.'),
 (5, 'Colon descendens', ['descendens'], 'Går nedover på venstre side.', ['ascendens']),
 (6, 'Colon sigmoideum', ['sigmoid'], 'S-formet del ned i bekkenet.'),
 (7, 'Endetarmen (rektum)', ['endetarm', 'rektum', 'rectum'], 'Lagrer avføringen før tømming.'),
 (8, 'Analkanalen / anus', ['anal', 'anus'], 'Har en indre (ikke viljestyrt) og en ytre (viljestyrt) lukkemuskel.'),
])
fig('skjelett_apr26', 'Muskel og skjelett', 'Skjelettet', 'skjelettet', 'NOKUT apr. 2026', [
 (1, 'Cranium (hodeskallen)', ['cranium', 'kranium', 'kraniet', 'hodeskall'], 'Beskytter hjernen.'),
 (2, 'Clavicula (kragebeinet)', ['clavicula', 'klavikula', 'kragebein'], 'Forbinder skulderbladet med brystbeinet.'),
 (3, 'Humerus (overarmsbeinet)', ['humerus', 'overarmsbein'], 'Rørknokkelen mellom skulder og albue.'),
 (4, 'Ulna (albubeinet)', ['ulna', 'albubein'], 'Ligger på lillefingersiden av underarmen.'),
 (5, 'Fibula (leggbeinet)', ['fibula', 'leggbein'], 'Den tynne knokkelen på utsiden av leggen.', ['tibia']),
 (6, 'Cervikalvirvel (halsvirvel)', ['cervikal', 'cervical', 'halsvirvel'], 'Vi har 7 halsvirvler (C1–C7).'),
 (7, 'Scapula (skulderbladet)', ['scapula', 'skapula', 'skulderblad'], 'Flat knokkel bak på brystkassen.'),
 (8, 'Costa (ribbein)', ['costa', 'kosta', 'ribbein'], 'Vi har 12 par ribbein.'),
 (9, 'Os sacrum (korsbeinet)', ['sacrum', 'sakrum', 'korsbein'], 'Fem sammenvokste virvler nederst i ryggen.'),
 (10, 'Femur (lårbeinet)', ['femur', 'larbein'], 'Kroppens lengste knokkel.'),
])
fig('virvel_apr24', 'Muskel og skjelett', 'Ryggsøylen', 'ryggvirvelen', 'NOKUT apr. 2024', [
 (1, 'Ryggtagg (processus spinosus)', ['ryggtagg', 'spinosus'], 'Peker bakover. Den du kjenner på ryggen.'),
 (2, 'Tverrtagg (processus transversus)', ['tverrtagg', 'transversus'], 'Peker til sidene. Feste for muskler.'),
 (3, 'Virvelkanalen / virvelhullet', ['virvelkanal', 'virvelhull', 'spinalkanal', 'canalis vertebralis', 'foramen vertebrale'], 'Her ligger ryggmargen beskyttet.'),
 (4, 'Bruskring (anulus fibrosus)', ['bruskring', 'anulus', 'annulus', 'fiberbrusk'], 'Ytre ring av fiberbrusk i mellomvirvelskiven.'),
 (5, 'Bløt kjerne (nucleus pulposus)', ['nucleus', 'pulposus', 'blot kjerne', 'kjerne'], 'Geléaktig kjerne som gir støtdemping. Presses ut ved prolaps.'),
 (6, 'Virvellegemet (corpus vertebrae)', ['virvellegem', 'corpus'], 'Den tykke delen foran som bærer vekten.'),
])
fig('kne_des18', 'Muskel og skjelett', 'Kneleddet', 'kneleddet', 'NOKUT des. 2018', [
 (1, 'Menisk (medial eller lateral)', ['menisk'], 'Halvmåneformet bruskskive mellom femur og tibia. Demper støt.'),
 (2, 'Menisk (medial eller lateral)', ['menisk'], 'Halvmåneformet bruskskive mellom femur og tibia. Demper støt.'),
 (3, 'Sidebånd (kollateralligament)', ['sidebånd', 'sideband', 'kollateral', 'sideligament'], 'Hindrer sideveis bevegelse i kneet.', ['kors', 'menisk']),
 (4, 'Korsbånd', ['korsband', 'korsbånd', 'cruciat', 'kors'], 'Hindrer at tibia glir fram eller bak i forhold til femur.'),
 (5, 'Skinnebeinet (tibia)', ['tibia', 'skinnebein'], 'Den tykke knokkelen på innsiden av leggen.', ['fibula']),
 (6, 'Leggbeinet (fibula)', ['fibula', 'leggbein'], 'Den tynne knokkelen på utsiden av leggen.', ['tibia']),
])
fig('muskler_des17', 'Muskel og skjelett', 'Muskler', 'musklene', 'NOKUT des. 2017', [
 (1, 'M. pectoralis major', ['pectoralis', 'pektoralis', 'brystmuskel'], 'Trekker armen fram og inn mot kroppen.'),
 (2, 'M. deltoideus', ['deltoid', 'deltamuskel'], 'Abduksjon i skulderen (løfter armen ut til siden).'),
 (3, 'M. biceps brachii', ['biceps'], 'Fleksjon i albuen.', ['triceps']),
 (4, 'M. latissimus dorsi', ['latissimus'], 'Trekker armen ned og bakover.'),
 (5, 'M. trapezius', ['trapezius', 'kappemuskel'], 'Løfter og trekker skulderbladene bakover.'),
 (6, 'M. triceps brachii', ['triceps'], 'Ekstensjon i albuen.', ['biceps', 'surae']),
])
fig('motorisk_aug20', 'Muskel og skjelett', 'Motorisk enhet', 'den motoriske enheten', 'NOKUT aug. 2020', [
 (1, 'Dendritter', ['dendritt'], 'Tar imot signaler til den motoriske nervecellen.'),
 (2, 'Ranviers innsnøring', ['ranvier', 'innsnoring'], 'Mellomrom i myelinet der impulsen hopper (saltatorisk ledning).'),
 (3, 'Myelinskjede', ['myelin', 'schwann'], 'Isolerer aksonet og gjør ledningen raskere.'),
 (4, 'Motoriske endeplater (nevromuskulære synapser)', ['endeplate', 'synaps', 'nerveende', 'nevromuskul', 'nervemuskel'], 'Her frigjøres acetylkolin til muskelfiberen.'),
 (5, 'Muskelfibre (skjelettmuskelceller)', ['muskelfib', 'muskelcelle', 'muskelfiber', 'skjelettmuskel'], 'Trekker seg sammen når de får signal.'),
])
fig('mann', 'Forplantning', 'Mannens kjønnsorganer', 'mannens kjønnsorganer', 'NOKUT des. 2016', [
 (1, 'Testikkel (testis)', ['testik', 'testis', 'testes'], 'Lager sædceller og testosteron.', ['bitestik']),
 (2, 'Urinrøret (urethra)', ['urinror', 'urethra', 'uretra'], 'Fører både urin og sæd ut gjennom penis.'),
 (3, 'Svamplegemet / penis', ['svamplegem', 'penis', 'corpus'], 'Ereksjonsvev som fylles med blod.'),
 (4, 'Sædlederen (ductus deferens)', ['saedleder', 'deferens', 'vas deferens'], 'Frakter sædcellene fra bitestikkelen til urinrøret.'),
 (5, 'Urinblæren', ['urinblaere', 'blaere', 'vesica'], 'Lagrer urin.', ['saedblaere', 'halskjertel', 'prostata']),
 (6, 'Sædblæren (vesicula seminalis)', ['saedblaere', 'seminal'], 'Lager mesteparten av sædvæsken, med fruktose som næring.', ['leder', 'deferens']),
 (7, 'Prostata (blærehalskjertelen)', ['prostata', 'blaerehalskjertel'], 'Lager sekret som gjør sædcellene bevegelige og nøytraliserer skjeden.'),
 (8, 'Bitestikkelen (epididymis)', ['bitestik', 'epididym'], 'Sædcellene modnes og lagres her.'),
])
fig('kvinne_apr18', 'Forplantning', 'Kvinnens kjønnsorganer', 'kvinnens kjønnsorganer', 'NOKUT apr. 2018', [
 (1, 'Eggstokken (ovarium)', ['eggstokk', 'ovari'], 'Lager eggceller, østrogen og progesteron.'),
 (2, 'Egglederen (tuba uterina)', ['eggleder', 'tuba', 'salping'], 'Fanger egget. Befruktningen skjer vanligvis her.'),
 (3, 'Livmoren (uterus)', ['livmor', 'uterus'], 'Her fester det befruktede egget seg og fosteret vokser.', ['eggleder', 'tuba']),
 (4, 'Skjeden (vagina)', ['skjede', 'vagina'], 'Muskelrør fra vulva til livmorhalsen. Fødselskanal.'),
 (5, 'Klitoris', ['klitoris', 'clitoris'], 'Ereksjonsvev med mange nerveender.'),
 (6, 'Kjønnsleppene (labia)', ['kjonnslepp', 'labia', 'labium'], 'Hudfolder som beskytter åpningene til skjeden og urinrøret.'),
])

QZ = []
for f in F:
    for it in f['items']:
        n, d, a, e = it[:4]
        q = dict(t=f['t'], s=f['s'], h=f['src'], img=f['img'],
                 q=f"Hva heter struktur *nummer {n}* på figuren av _{f['navn']}_?", a=a, d=d, e=e)
        if len(it) > 4: q['x'] = it[4]
        QZ.append(q)

# Beskriv-oppgaver: krever at flere deler er med (k-grupper, n må treffe)
def beskriv(img, t, s, src, q, k, n, d, e):
    QZ.append(dict(t=t, s=s, h=src, img='img/eks_' + img + '.jpg', q=q, k=k, n=n, d=d, e=e))

beskriv('nervecelle_apr26', 'Nervesystemet', 'Nervecellen', 'NOKUT apr. 2026',
 'Hva er *struktur 2* på figuren, og hvilken _funksjon_ har den?',
 [['myelin'], ['isoler', 'raskere', 'fortere', 'hopper', 'saltatorisk', 'hastighet', 'fart']], 2,
 'Myelinskjeden. Den isolerer aksonet, så impulsen hopper mellom Ranviers innsnøringer og går mye raskere.',
 'Saltatorisk ledning: aksjonspotensialet oppstår bare i innsnøringene og «hopper» mellom dem.')
beskriv('spiro_des22', 'Respirasjon', 'Lungevolumer', 'NOKUT des. 2022 / aug. 2022',
 'Hvilke lungevolumer viser *tall 2* og *tall 4* på spirometrifiguren?',
 [['vitalkap', 'vk'], ['tidevolum', 'respirasjonsvolum', 'tidalvolum']], 2,
 '2 er vitalkapasiteten, 4 er tidevolumet',
 'Vitalkapasiteten er største utpust etter største innpust (ca. 5 l). Tidevolumet er det vi puster inn og ut i hvile (ca. 0,5 l).')
beskriv('o2kurve', 'Respirasjon', 'Oksygenmetning', 'NOKUT apr. 2022',
 'Bruk *oksygenmetningskurven*: hvor høy er metningen av hemoglobin ved et _PO₂ på 6 kPa_, og hvorfor er det nyttig at kurven er bratt her?',
 [['80'], ['avgi', 'slipp', 'frigj', 'vev', 'gir fra seg', 'lose']], 2,
 'Ca. 80 %. I den bratte delen avgir hemoglobin mye O₂ ved små fall i partialtrykket.',
 'I vevene er PO₂ lavt, og der gir en liten trykkendring stor endring i metning. Over ca. 8 kPa er kurven flat (ca. 96 %), så metningen holder seg selv om PO₂ i lungene faller litt.')
beskriv('syklus', 'Hjerte og sirkulasjon', 'Hjertesyklusen', 'NOKUT des. 2024 / aug. 2022 / apr. 2021',
 'Figuren viser trykket i aorta (rød), venstre ventrikkel (grønn) og venstre atrium (gul). Ved hvilket *punkt (1–4)* åpner _aortaklaffen_, og hvorfor åpner den akkurat da?',
 [['2', 'punkt 2'], ['hoyere', 'overstiger', 'storre', 'over trykket', 'mer enn']], 2,
 'Punkt 2: trykket i venstre ventrikkel blir høyere enn trykket i aorta.',
 'Punkt 1: mitralklaffen lukkes. Punkt 3: aortaklaffen lukkes (dikrot hakk). Punkt 4: mitralklaffen åpnes.')
beskriv('nefron_des24', 'Nyrer', 'Nefronet', 'NOKUT des. 2024',
 'I hvilket *område (1–8)* foregår _filtrasjon_, og hva er det som filtreres?',
 [['6', 'glomerul'], ['plasma', 'vann', 'salter', 'glukose', 'sma molekyl', 'primaerurin', 'raurin', 'preurin', 'filtrat']], 2,
 'Område 6, glomerulus: vann og små molekyler (salter, glukose, urea) filtreres fra blodet til Bowmans rom.',
 'Blodceller og store proteiner blir igjen i blodet. Ca. 170–180 liter filtreres per døgn.')
beskriv('nefron_des24', 'Nyrer', 'Nefronet', 'NOKUT des. 2024',
 'I hvilke *områder (1–8)* foregår _reabsorpsjon_?',
 [['2'], ['4'], ['7'], ['8']], 4,
 '2, 4, 7 og 8 (proksimale tubulus, Henles sløyfe, distale tubulus og samlerør)',
 'Mesteparten tas tilbake i proksimale tubulus. Finjusteringen med aldosteron og ADH skjer i distale tubulus og samlerør.')
beskriv('kvinne_des25', 'Forplantning', 'Kvinnens kjønnsorganer', 'NOKUT des. 2025',
 'I hvilken *struktur (1–6)* skal det befruktede egget normalt feste seg, og hva heter laget det fester seg i?',
 [['3', 'livmor', 'uterus'], ['endometri', 'slimhinne']], 2,
 '3, livmoren. Egget fester seg i slimhinnen (endometriet).',
 'Endometriet er bygget opp av østrogen og gjort klart av progesteron i sekresjonsfasen.')
beskriv('mens', 'Forplantning', 'Menstruasjonssyklusen', 'NOKUT des. 2018 / aug. 2019 / des. 2021',
 'Se på hormonkurvene. Hva skjer med *LH* rett før eggløsningen, og hva utløser det?',
 [['topp', 'oker kraftig', 'stiger kraftig', 'oker', 'stiger', 'hoyest', 'oke'], ['eggl', 'ovulasjon']], 2,
 'LH får en kraftig topp, som utløser eggløsningen.',
 'Den høye østrogenmengden fra follikkelen utløser LH-toppen. Etter eggløsningen blir follikkelen til det gule legemet.')
beskriv('mens', 'Forplantning', 'Menstruasjonssyklusen', 'NOKUT des. 2018 / aug. 2019',
 'Hvilket *hormon* er høyest i _dag 15–28_ på figuren, og hva er det som lager det?',
 [['progesteron'], ['gule legem', 'gult legem', 'corpus luteum']], 2,
 'Progesteron, fra det gule legemet (corpus luteum)',
 'Progesteron gjør endometriet klart til å ta imot et befruktet egg. Uten befruktning dør det gule legemet, og progesteronet faller.')

open('site/quizbilde.js', 'w').write('/* Generert av bildeq.py: Skriv svaret-spørsmål med figur */\nwindow.QZ.push(...' + json.dumps(QZ, ensure_ascii=False, indent=0) + ');\n')
print(len(QZ))
