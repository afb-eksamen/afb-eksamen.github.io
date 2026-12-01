FIGS = {
"makromolekyler": """<svg viewBox="0 0 400 220" role="img" aria-label="Tre næringsstoffgrupper og byggesteinene deres">
<rect x="10" y="20" width="120" height="70" rx="10" class="y"/><text x="70" y="45" class="th" text-anchor="middle">Karbohydrat</text><text x="70" y="65" class="ts" text-anchor="middle">stivelse, glykogen</text>
<rect x="140" y="20" width="120" height="70" rx="10" class="r"/><text x="200" y="45" class="th" text-anchor="middle">Protein</text><text x="200" y="65" class="ts" text-anchor="middle">enzymer, muskler</text>
<rect x="270" y="20" width="120" height="70" rx="10" class="b"/><text x="330" y="45" class="th" text-anchor="middle">Fett</text><text x="330" y="65" class="ts" text-anchor="middle">triglyserid</text>
<path d="M70 92 V122 M200 92 V122 M330 92 V122" class="ln" marker-end="url(#ah)"/>
<g class="y"><circle cx="45" cy="145" r="10"/><circle cx="70" cy="145" r="10"/><circle cx="95" cy="145" r="10"/></g>
<g class="r"><rect x="168" y="137" width="16" height="16" rx="3"/><rect x="192" y="137" width="16" height="16" rx="3"/><rect x="216" y="137" width="16" height="16" rx="3"/></g>
<rect x="300" y="130" width="12" height="32" class="g"/><path d="M314 136 H360 M314 146 H360 M314 156 H360" class="lb" stroke-width="3"/>
<text x="70" y="182" class="th" text-anchor="middle">monosakkarider</text><text x="70" y="198" class="ts" text-anchor="middle">glukose</text>
<text x="200" y="182" class="th" text-anchor="middle">aminosyrer</text><text x="200" y="198" class="ts" text-anchor="middle">20 typer</text>
<text x="330" y="182" class="th" text-anchor="middle">glyserol +</text><text x="330" y="198" class="ts" text-anchor="middle">3 fettsyrer</text>
</svg>""",
"ioner": """<svg viewBox="0 0 400 220" role="img" aria-label="Ionefordeling inne i og utenfor cellen">
<rect x="20" y="30" width="360" height="160" rx="14" class="y" opacity="0.5"/>
<ellipse cx="240" cy="115" rx="100" ry="60" class="b"/>
<text x="200" y="22" class="th" text-anchor="middle">Utenfor (ekstracellulært)</text>
<text x="40" y="70" class="th">Na⁺ høy</text><text x="40" y="90" class="ts">Cl⁻ høy</text><text x="40" y="110" class="ts">Ca²⁺ høy</text>
<text x="300" y="185" class="ts">K⁺ lav</text>
<text x="240" y="100" class="th" text-anchor="middle">Inne i cellen</text>
<text x="240" y="122" class="th" text-anchor="middle">K⁺ høy</text>
<text x="240" y="142" class="ts" text-anchor="middle">Na⁺ lav · proteiner (−)</text>
<text x="200" y="212" class="ts" text-anchor="middle">Na⁺/K⁺-pumpen: 3 Na⁺ ut, 2 K⁺ inn (ATP)</text>
</svg>""",
"transport": """<svg viewBox="0 0 400 240" role="img" aria-label="Passiv og aktiv transport over cellemembranen">
<rect x="10" y="100" width="380" height="40" class="y"/>
<text x="395" y="90" class="ts" text-anchor="end">utsiden</text><text x="395" y="160" class="ts" text-anchor="end">innsiden</text>
<path d="M50 40 V150" class="ln" marker-end="url(#ah)"/><text x="50" y="30" class="th" text-anchor="middle">Diffusjon</text><text x="50" y="180" class="ts" text-anchor="middle">O₂, CO₂</text>
<rect x="118" y="96" width="24" height="48" class="g"/><path d="M130 40 V150" class="ln" marker-end="url(#ah)"/><text x="130" y="30" class="th" text-anchor="middle">Kanal/bærer</text><text x="130" y="180" class="ts" text-anchor="middle">fasilitert</text>
<path d="M215 40 V150" class="lb" stroke-dasharray="4 3" marker-end="url(#ah)"/><text x="215" y="30" class="th" text-anchor="middle">Osmose</text><text x="215" y="180" class="ts" text-anchor="middle">vann</text>
<rect x="290" y="96" width="34" height="48" rx="6" class="r"/><path d="M307 150 V40" class="lr" marker-end="url(#ah)"/><text x="307" y="30" class="th" text-anchor="middle">Pumpe</text><text x="307" y="180" class="ts" text-anchor="middle">mot gradient</text><text x="340" y="125" class="tr">ATP</text>
<text x="130" y="218" class="tb" text-anchor="middle">PASSIV: med gradienten, ingen ATP</text>
<text x="330" y="218" class="tr" text-anchor="middle">AKTIV: krever ATP</text>
</svg>""",
"hvilepotensial": """<svg viewBox="0 0 400 220" role="img" aria-label="Hvilemembranpotensialet">
<rect x="10" y="90" width="380" height="40" class="y"/>
<text x="20" y="40" class="th">Utsiden: + + +</text><text x="20" y="60" class="ts">mye Na⁺</text>
<text x="20" y="170" class="th">Innsiden: − − − (ca. −70 mV)</text><text x="20" y="190" class="ts">mye K⁺, negative proteiner</text>
<rect x="230" y="86" width="24" height="48" class="g"/><path d="M242 140 V40" class="lb" marker-end="url(#ah)"/><text x="262" y="40" class="tb">K⁺ lekker ut</text>
<rect x="320" y="86" width="40" height="48" rx="6" class="r"/><text x="340" y="114" class="ts" text-anchor="middle">pumpe</text>
<text x="340" y="70" class="tr" text-anchor="middle">3 Na⁺ ut</text><text x="340" y="160" class="tr" text-anchor="middle">2 K⁺ inn</text>
<text x="200" y="212" class="ts" text-anchor="middle">K⁺-lekkasje + Na⁺/K⁺-pumpen gjør innsiden negativ</text>
</svg>""",
"hematopoiese": """<svg viewBox="0 0 400 240" role="img" aria-label="Bloddannelse fra stamcelle">
<circle cx="200" cy="30" r="20" class="y"/><text x="230" y="34" class="th">stamcelle (rød beinmarg)</text>
<path d="M190 50 L110 90 M210 50 L290 90" class="ln" marker-end="url(#ah)"/>
<rect x="40" y="94" width="140" height="34" rx="8" class="r"/><text x="110" y="116" class="th" text-anchor="middle">Myelogen</text>
<rect x="220" y="94" width="140" height="34" rx="8" class="b"/><text x="290" y="116" class="th" text-anchor="middle">Lymfoid</text>
<path d="M70 130 L40 165 M110 130 V165 M150 130 L180 165" class="ln"/>
<path d="M260 130 L240 165 M290 130 V165 M320 130 L340 165" class="ln"/>
<text x="36" y="182" class="ts" text-anchor="middle">erytrocytt</text><text x="110" y="196" class="ts" text-anchor="middle">trombocytt</text>
<text x="180" y="182" class="ts" text-anchor="middle">granulocytt,</text><text x="180" y="196" class="ts" text-anchor="middle">monocytt</text>
<text x="240" y="182" class="ts" text-anchor="middle">B-celle</text><text x="295" y="182" class="ts" text-anchor="middle">T-celle</text><text x="350" y="182" class="ts" text-anchor="middle">NK-celle</text>
<text x="200" y="228" class="ts" text-anchor="middle">EPO styrer erytrocyttene</text>
</svg>""",
"stottevev": """<svg viewBox="0 0 400 220" role="img" aria-label="Fire typer støttevev">
<rect x="10" y="20" width="185" height="85" rx="10" class="y"/><text x="102" y="42" class="th" text-anchor="middle">Bindevev</text>
<path d="M30 70 Q70 55 110 75 Q150 90 180 65 M30 85 Q80 95 120 80 Q150 70 180 90" class="ln" fill="none"/><text x="102" y="100" class="ts" text-anchor="middle">fibre: kollagen, elastin</text>
<rect x="205" y="20" width="185" height="85" rx="10" class="g"/><text x="297" y="42" class="th" text-anchor="middle">Fettvev</text>
<circle cx="250" cy="72" r="13" class="bx"/><circle cx="280" cy="72" r="13" class="bx"/><circle cx="310" cy="72" r="13" class="bx"/><circle cx="340" cy="72" r="13" class="bx"/><text x="297" y="100" class="ts" text-anchor="middle">lager, isolasjon</text>
<rect x="10" y="115" width="185" height="85" rx="10" class="b"/><text x="102" y="137" class="th" text-anchor="middle">Brusk</text>
<circle cx="60" cy="165" r="6" class="fb"/><circle cx="100" cy="160" r="6" class="fb"/><circle cx="140" cy="168" r="6" class="fb"/><text x="102" y="195" class="ts" text-anchor="middle">ingen blodårer</text>
<rect x="205" y="115" width="185" height="85" rx="10" class="r"/><text x="297" y="137" class="th" text-anchor="middle">Beinvev</text>
<circle cx="297" cy="167" r="20" class="bx"/><circle cx="297" cy="167" r="12" class="bx"/><circle cx="297" cy="167" r="4" class="fr"/><text x="297" y="195" class="ts" text-anchor="middle">kalsium og fosfat</text>
</svg>""",
"ns-inndeling": """<svg viewBox="0 0 400 250" role="img" aria-label="Inndeling av nervesystemet">
<rect x="140" y="10" width="120" height="34" rx="8" class="y"/><text x="200" y="32" class="th" text-anchor="middle">Nervesystemet</text>
<path d="M170 46 L100 72 M230 46 L300 72" class="ln"/>
<rect x="30" y="74" width="140" height="44" rx="8" class="b"/><text x="100" y="94" class="th" text-anchor="middle">CNS</text><text x="100" y="110" class="ts" text-anchor="middle">hjerne + ryggmarg</text>
<rect x="230" y="74" width="140" height="44" rx="8" class="g"/><text x="300" y="94" class="th" text-anchor="middle">PNS</text><text x="300" y="110" class="ts" text-anchor="middle">nerver ut i kroppen</text>
<path d="M270 120 L220 150 M330 120 L340 150" class="ln"/>
<rect x="150" y="152" width="130" height="40" rx="8" class="bx"/><text x="215" y="170" class="th" text-anchor="middle">Somatisk</text><text x="215" y="186" class="ts" text-anchor="middle">viljestyrt</text>
<rect x="290" y="152" width="105" height="40" rx="8" class="r"/><text x="342" y="170" class="th" text-anchor="middle">Autonomt</text><text x="342" y="186" class="ts" text-anchor="middle">indre organer</text>
<path d="M320 194 L300 216 M365 194 L380 216" class="ln"/>
<text x="290" y="232" class="ts" text-anchor="middle">sympatisk</text><text x="398" y="232" class="ts" text-anchor="end">parasympatisk</text>
<text x="20" y="160" class="ts">sensorisk inn →</text><text x="20" y="178" class="ts">← motorisk ut</text>
</svg>""",
"myelin": """<svg viewBox="0 0 400 210" role="img" aria-label="Ledning med og uten myelin">
<text x="10" y="24" class="th">Uten myelin: kontinuerlig, langsom</text>
<line x1="20" y1="50" x2="380" y2="50" class="ln" stroke-width="4"/>
<path d="M30 40 Q40 30 50 40 T70 40 T90 40 T110 40 T130 40 T150 40 T170 40" class="lr" fill="none"/>
<text x="10" y="104" class="th">Med myelin: hopper mellom innsnøringer, rask</text>
<line x1="20" y1="140" x2="380" y2="140" class="ln" stroke-width="4"/>
<g class="y"><rect x="30" y="128" width="70" height="24" rx="10"/><rect x="110" y="128" width="70" height="24" rx="10"/><rect x="190" y="128" width="70" height="24" rx="10"/><rect x="270" y="128" width="70" height="24" rx="10"/></g>
<path d="M105 120 Q145 90 185 120 M185 120 Q225 90 265 120" class="lr" fill="none" marker-end="url(#ah)"/>
<text x="65" y="175" class="ts" text-anchor="middle">myelinskjede</text>
<text x="185" y="175" class="ts" text-anchor="middle">Ranviers</text><text x="185" y="189" class="ts" text-anchor="middle">innsnøring</text>
<text x="330" y="200" class="ts" text-anchor="middle">saltatorisk ledning</text>
</svg>""",
"ryggmarg": """<svg viewBox="0 0 400 240" role="img" aria-label="Tverrsnitt av ryggmargen med nerverøtter">
<ellipse cx="200" cy="110" rx="110" ry="80" class="y"/>
<path d="M200 50 Q160 60 150 90 Q140 110 160 115 Q140 125 150 150 Q170 175 200 165 Q230 175 250 150 Q260 125 240 115 Q260 110 250 90 Q240 60 200 50z" class="bx"/>
<circle cx="200" cy="110" r="4" class="fm"/>
<path d="M90 80 L20 60" class="lb" stroke-width="3"/><ellipse cx="55" cy="70" rx="12" ry="8" class="b"/>
<path d="M95 140 L20 160" class="lr" stroke-width="3"/>
<text x="10" y="45" class="tb">bakre rot (sensorisk)</text><text x="10" y="90" class="ts">spinalganglion</text>
<text x="10" y="185" class="tr">fremre rot (motorisk)</text>
<text x="200" y="115" class="ts" text-anchor="middle" dy="30">grå</text>
<text x="318" y="60" class="th">hvit</text><text x="318" y="76" class="ts">baner</text>
<text x="318" y="120" class="th">grå</text><text x="318" y="136" class="ts">cellekropper</text><path d="M314 116 L250 115" class="ln"/>
<text x="200" y="225" class="ts" text-anchor="middle">bak ↑ (dorsalt) · foran ↓ (ventralt)</text>
</svg>""",
"graa-hvit": """<svg viewBox="0 0 400 220" role="img" aria-label="Grå og hvit substans i hjernen og ryggmargen">
<path d="M30 120 Q30 30 130 30 Q190 30 190 120 Q190 200 110 200 Q30 200 30 120z" class="bx"/>
<path d="M40 120 Q40 40 130 40 Q180 40 180 120 Q180 190 110 190 Q40 190 40 120z" class="r" opacity="0.5"/>
<path d="M55 120 Q55 55 130 55 Q165 55 165 120 Q165 175 110 175 Q55 175 55 120z" class="bx"/>
<text x="110" y="122" class="ts" text-anchor="middle">hvit (inne)</text><text x="110" y="20" class="th" text-anchor="middle">Hjernen</text><text x="110" y="215" class="tr" text-anchor="middle">grå bark ytterst</text>
<ellipse cx="300" cy="120" rx="75" ry="60" class="bx"/>
<path d="M300 75 Q270 85 265 105 Q285 120 265 140 Q275 160 300 160 Q325 160 335 140 Q315 120 335 105 Q330 85 300 75z" class="r" opacity="0.5"/>
<text x="300" y="20" class="th" text-anchor="middle">Ryggmargen</text><text x="300" y="215" class="tr" text-anchor="middle">grå inne (sommerfugl)</text><text x="300" y="196" class="ts" text-anchor="middle">hvit ytterst</text>
</svg>""",
"hjernedeler": """<svg viewBox="0 0 400 240" role="img" aria-label="Hjernens fire hoveddeler fra siden">
<path d="M60 130 Q40 60 120 35 Q200 10 280 40 Q350 70 340 130 Q330 160 280 160 L150 165 Q80 165 60 130z" class="r" opacity="0.7"/>
<path d="M265 160 Q330 160 330 190 Q320 220 270 215 Q240 205 245 180z" class="y"/>
<ellipse cx="200" cy="130" rx="40" ry="22" class="b"/>
<path d="M215 150 Q225 180 225 230" class="g" stroke-width="2"/><rect x="205" y="160" width="26" height="70" rx="10" class="g"/>
<text x="150" y="80" class="th">Storhjernen</text><text x="150" y="96" class="ts">bevissthet, bark</text>
<text x="200" y="134" class="th" text-anchor="middle">Mellomhjernen</text>
<text x="290" y="232" class="th">Lillehjernen</text><text x="300" y="248" class="ts"></text>
<text x="100" y="200" class="th">Hjernestammen</text><text x="100" y="216" class="ts">pust, sirkulasjon</text><path d="M196 196 L204 196" class="ln"/>
<text x="20" y="20" class="ts">foran ←</text>
</svg>""",
"hjernenerver": """<svg viewBox="0 0 400 260" role="img" aria-label="Hjernenerver du må kunne">
<rect x="10" y="10" width="50" height="240" rx="20" class="y" opacity="0.6"/><text x="35" y="140" class="ts" text-anchor="middle" transform="rotate(-90 35 135)">hjernen / stammen</text>
<text x="80" y="35" class="ts">I olfactorius · lukt</text><path d="M60 31 H74" class="ln"/><text x="80" y="65" class="ts">II opticus · syn</text><path d="M60 61 H74" class="ln"/><text x="80" y="95" class="ts">III oculomotorius · øyebevegelse</text><path d="M60 91 H74" class="ln"/><text x="80" y="125" class="ts">V trigeminus · ansiktsfølelse</text><path d="M60 121 H74" class="ln"/><text x="80" y="155" class="ts">VII facialis · mimikk</text><path d="M60 151 H74" class="ln"/><text x="80" y="185" class="ts">VIII vestibulocochlearis · hørsel, balanse</text><path d="M60 181 H74" class="ln"/><text x="80" y="215" class="ts">X vagus · parasympatikus</text><path d="M60 211 H74" class="ln"/><text x="80" y="245" class="ts">XII hypoglossus · tunge</text><path d="M60 241 H74" class="ln"/>
</svg>""",
"hjerneblod": """<svg viewBox="0 0 400 250" role="img" aria-label="Arterier fra halsen til hjernen">
<ellipse cx="200" cy="70" rx="120" ry="55" class="bx"/>
<ellipse cx="200" cy="95" rx="50" ry="22" class="lr" fill="none" stroke-width="3"/>
<path d="M160 240 V100 M240 240 V100" class="lr" stroke-width="5"/>
<path d="M185 240 V140 Q190 120 200 117 M215 240 V140 Q210 120 200 117" class="lr" stroke-width="3" fill="none"/>
<path d="M150 95 Q100 60 90 40 M250 95 Q300 60 310 40 M200 73 V30" class="lr" stroke-width="2" fill="none"/>
<text x="20" y="220" class="tr">a. carotis interna</text><path d="M128 216 L158 210" class="ln"/>
<text x="250" y="220" class="tr">a. vertebralis</text><path d="M248 216 L217 210" class="ln"/>
<text x="20" y="100" class="th">Willis' ring</text><path d="M96 96 L150 96" class="ln"/>
<text x="290" y="30" class="ts">a. cerebri media</text>
<text x="208" y="28" class="ts">anterior</text>
<text x="230" y="140" class="ts">a. basilaris</text>
</svg>""",
"bhb": """<svg viewBox="0 0 400 220" role="img" aria-label="Blod-hjerne-barrieren">
<rect x="30" y="60" width="200" height="90" rx="45" class="r"/>
<g class="bx"><rect x="40" y="55" width="40" height="12" rx="4"/><rect x="82" y="55" width="40" height="12" rx="4"/><rect x="124" y="55" width="40" height="12" rx="4"/><rect x="166" y="55" width="40" height="12" rx="4"/></g>
<path d="M81 55 V67 M123 55 V67 M165 55 V67" class="lr" stroke-width="3"/>
<ellipse cx="160" cy="35" rx="40" ry="14" class="g"/><text x="160" y="39" class="ts" text-anchor="middle">astrocytt</text>
<path d="M140 46 L120 56 M175 46 L185 56" class="ln"/>
<text x="130" y="110" class="th" text-anchor="middle">kapillær</text>
<text x="250" y="60" class="th">tette forbindelser</text><text x="250" y="76" class="ts">mellom endotelcellene</text>
<text x="250" y="115" class="tb">slipper gjennom:</text><text x="250" y="131" class="ts">O₂, CO₂, glukose,</text><text x="250" y="145" class="ts">fettløselige stoffer</text>
<text x="250" y="175" class="tr">stopper:</text><text x="250" y="191" class="ts">mikrober, mange</text><text x="250" y="205" class="ts">legemidler</text>
</svg>""",
}
