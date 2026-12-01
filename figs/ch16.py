FIGS = {
"fordoyelse": """<svg viewBox="0 0 400 330" role="img" aria-label="Fordøyelseskanalen og organene rundt">
<path d="M200 10 V90" class="ln" stroke-width="6"/>
<path d="M205 90 Q260 80 265 115 Q268 150 225 150 L210 150" class="y" stroke-width="2"/>
<path d="M130 70 Q140 55 195 75 L195 110 Q150 120 125 105z" class="r"/>
<ellipse cx="170" cy="118" rx="12" ry="8" class="g"/>
<path d="M210 150 Q185 155 185 175 Q190 190 225 180" class="ln" stroke-width="5" fill="none"/>
<rect x="220" y="158" width="60" height="14" rx="6" class="y"/>
<path d="M120 300 V205 H290 V285 Q290 300 240 305 L215 318" class="lb" style="stroke-width:12px" fill="none" opacity="0.6"/>
<path d="M215 182 Q170 195 205 228 Q250 240 205 255 Q160 265 200 285" class="ln" stroke-width="5" fill="none"/>
<path d="M120 300 Q110 315 125 318" class="ln" stroke-width="3" fill="none"/>
<text x="210" y="24" class="ts">spiserør</text>
<text x="40" y="70" class="th">Lever</text><text x="20" y="130" class="ts">galleblære</text><path d="M78 126 L158 120" class="ln"/>
<text x="275" y="110" class="th">Magesekk</text>
<text x="290" y="168" class="ts">pankreas</text>
<text x="130" y="180" class="ts" text-anchor="end">duodenum</text><path d="M134 176 L186 172" class="ln"/>
<text x="225" y="262" class="th">Tynntarm</text>
<text x="300" y="235" class="tb">Tykktarm</text>
<text x="20" y="250" class="ts">colon asc.</text><text x="20" y="300" class="ts">cøkum + appendix</text>
<text x="230" y="325" class="ts">endetarm → anus</text>
</svg>""",
"tarmvegg": """<svg viewBox="0 0 400 230" role="img" aria-label="Tarmveggens fire lag">
<rect x="20" y="30" width="360" height="30" class="y"/><text x="30" y="50" class="th">Mukosa</text><text x="200" y="50" class="ts">epitel, kjertler (mot lumen)</text>
<rect x="20" y="60" width="360" height="40" class="bx"/><text x="30" y="85" class="th">Submukosa</text><text x="200" y="85" class="ts">bindevev, blodårer, nerver</text>
<rect x="20" y="100" width="360" height="30" class="r"/><text x="30" y="120" class="th">Muscularis: ring</text>
<rect x="20" y="130" width="360" height="30" class="r"/><text x="30" y="150" class="th">Muscularis: langs</text><text x="200" y="135" class="ts">glatt muskel</text>
<rect x="20" y="160" width="360" height="22" class="g"/><text x="30" y="176" class="th">Serosa</text><text x="200" y="176" class="ts">bukhinnen</text>
<text x="20" y="20" class="ts">LUMEN ↑ innerst</text><text x="20" y="205" class="ts">utsiden ↓</text>
<text x="380" y="220" class="ts" text-anchor="end">peristaltikk skyver · segmentering blander</text>
</svg>""",
"tann": """<svg viewBox="0 0 400 270" role="img" aria-label="Tann med emalje, dentin, pulpa og rot">
<path d="M130 30 Q200 0 270 30 L265 110 L245 250 Q225 260 215 200 L200 140 L185 200 Q175 260 155 250 L135 110z" class="y"/>
<path d="M145 40 Q200 15 255 40 L250 110 L238 235 Q228 245 222 200 L200 125 L178 200 Q172 245 162 235 L150 110z" class="bx"/>
<path d="M175 60 Q200 50 225 60 L220 110 L215 215 L200 130 L185 215 L180 110z" class="r"/>
<rect x="100" y="110" width="200" height="22" class="g" opacity="0.6"/>
<rect x="100" y="132" width="200" height="120" class="b" opacity="0.35"/>
<text x="290" y="34" class="th">Emalje</text><path d="M286 30 L262 32" class="ln"/>
<text x="290" y="76" class="th">Dentin</text><path d="M286 72 L248 70" class="ln"/>
<text x="20" y="80" class="th">Pulpa</text><text x="20" y="96" class="ts">blodårer, nerver</text><path d="M70 82 L185 80" class="ln"/>
<text x="305" y="125" class="ts">tannkjøtt</text>
<text x="310" y="190" class="ts">kjevebein</text>
<text x="20" y="200" class="ts">rotkanal</text><path d="M66 196 L190 180" class="ln"/>
<text x="20" y="40" class="tb">krone</text><text x="20" y="126" class="tb">hals</text><text x="20" y="240" class="tb">rot</text>
</svg>""",
"magesekk": """<svg viewBox="0 0 400 260" role="img" aria-label="Magesekken med deler og celler">
<path d="M120 30 Q100 30 95 60 Q70 120 110 180 Q160 240 260 210 Q300 200 310 180 L330 182 L330 165 L305 160 Q250 175 200 140 Q170 110 170 60 Q165 20 120 30z" class="r"/>
<path d="M120 10 V32" class="ln" stroke-width="6"/>
<text x="130" y="16" class="ts">spiserør</text>
<text x="60" y="40" class="ts">fundus</text><text x="40" y="76" class="ts">cardia</text><text x="125" y="130" class="th">corpus</text><text x="230" y="200" class="ts">antrum</text>
<text x="338" y="178" class="th">pylorus</text>
<rect x="200" y="20" width="190" height="110" rx="10" class="bx"/>
<text x="210" y="40" class="ts">hovedceller → pepsinogen</text>
<text x="210" y="60" class="ts">parietalceller → HCl,</text><text x="226" y="74" class="ts">intrinsisk faktor</text>
<text x="210" y="94" class="ts">slimceller → slim, HCO₃⁻</text>
<text x="210" y="114" class="ts">hormonceller → gastrin</text>
<text x="20" y="250" class="ts">pH 1–2 · elter maten til kymus · midlertidig lager</text>
</svg>""",
"lever-galle": """<svg viewBox="0 0 400 270" role="img" aria-label="Lever, galleblære, gallegang og pankreas mot duodenum">
<path d="M20 30 Q120 10 240 40 Q250 70 200 90 Q120 110 40 90 Q10 70 20 30z" class="r"/><text x="110" y="60" class="th">Lever</text>
<ellipse cx="150" cy="120" rx="18" ry="28" class="g"/><text x="100" y="160" class="ts">galleblære</text>
<path d="M180 90 V140" class="ln" stroke-width="3"/><path d="M160 105 L180 120" class="ln" stroke-width="3"/>
<path d="M180 140 V190" class="ln" stroke-width="3"/>
<text x="190" y="120" class="ts">ductus choledochus</text>
<path d="M150 170 Q130 230 180 245 Q220 250 240 230" class="lb" style="stroke-width:16px" fill="none" opacity="0.6"/>
<text x="60" y="230" class="th">Duodenum</text>
<path d="M190 190 Q260 170 380 180 L380 200 Q270 200 200 205z" class="y"/><text x="290" y="195" class="th">Pankreas</text>
<circle cx="180" cy="196" r="6" class="fr"/><text x="192" y="225" class="tr">papilla Vateri</text>
<text x="250" y="40" class="ts">v. portae + a. hepatica inn</text>
</svg>""",
"villus": """<svg viewBox="0 0 400 260" role="img" aria-label="Tarmtott med kapillærer og lymfekar">
<path d="M120 240 V80 Q120 30 200 30 Q280 30 280 80 V240" class="y"/>
<path d="M150 230 V90 Q150 60 200 60 Q250 60 250 90 V230" class="lr" stroke-width="2.5" fill="none"/>
<path d="M200 230 V75" class="lb" stroke-width="4"/>
<path d="M128 70 l-6 -6 M140 52 l-4 -8 M160 40 l-2 -8 M200 34 v-8 M240 40 l2 -8 M260 52 l4 -8 M272 70 l6 -6" class="ln"/>
<text x="290" y="40" class="ts">mikrovilli</text>
<text x="290" y="120" class="tr">blodkapillærer</text><text x="290" y="136" class="ts">sukker, aminosyrer</text><text x="290" y="152" class="ts">→ portvenen</text>
<text x="10" y="120" class="tb">lymfekar</text><text x="10" y="136" class="ts">fett (kylomikroner)</text><text x="10" y="152" class="ts">→ lymfen</text>
<path d="M70 126 L196 140" class="ln"/>
<text x="200" y="256" class="ts" text-anchor="middle">folder → villi → mikrovilli = stor flate</text>
</svg>""",
"tykktarm": """<svg viewBox="0 0 400 260" role="img" aria-label="Tykktarmens deler">
<path d="M90 220 V60 H300 V200 Q300 230 250 230 Q220 230 205 250" class="lb" style="stroke-width:22px" fill="none" stroke-linejoin="round" opacity="0.6"/>
<path d="M90 220 Q90 240 100 245" class="ln" stroke-width="4" fill="none"/>
<text x="20" y="235" class="ts">cøkum</text><text x="40" y="255" class="ts">appendix</text>
<text x="74" y="140" class="ts" text-anchor="end">ascendens</text>
<text x="200" y="44" class="th" text-anchor="middle">transversum</text>
<text x="316" y="140" class="ts">descendens</text>
<text x="300" y="250" class="th">sigmoideum</text>
<text x="200" y="140" class="ts" text-anchor="middle">tynntarm (inni)</text>
<text x="200" y="200" class="ts" text-anchor="middle">vann og Na⁺ ut · vitamin K</text>
</svg>""",
"nedbrytning": """<svg viewBox="0 0 400 230" role="img" aria-label="Hvor nedbrytningen av karbohydrater, proteiner og fett starter">
<text x="80" y="20" class="th" text-anchor="middle">Munn</text><text x="200" y="20" class="th" text-anchor="middle">Magesekk</text><text x="330" y="20" class="th" text-anchor="middle">Tynntarm</text>
<line x1="140" y1="28" x2="140" y2="200" class="ln" stroke-dasharray="3 3"/><line x1="260" y1="28" x2="260" y2="200" class="ln" stroke-dasharray="3 3"/>
<rect x="30" y="40" width="360" height="40" rx="8" class="y"/><text x="40" y="58" class="th">Karbohydrat</text><text x="40" y="73" class="ts">amylase</text><text x="380" y="66" class="ts" text-anchor="end">→ monosakkarider → blod</text>
<rect x="150" y="95" width="240" height="40" rx="8" class="r"/><text x="160" y="113" class="th">Protein</text><text x="160" y="128" class="ts">pepsin, trypsin</text><text x="380" y="121" class="ts" text-anchor="end">→ aminosyrer → blod</text>
<rect x="270" y="150" width="120" height="50" rx="8" class="b"/><text x="280" y="168" class="th">Fett</text><text x="280" y="182" class="ts">galle + lipase</text><text x="280" y="196" class="ts">→ lymfen</text>
<text x="200" y="222" class="ts" text-anchor="middle">blod → portvenen → leveren</text>
</svg>""",
"jern": """<svg viewBox="0 0 400 200" role="img" aria-label="Jernets vei i kroppen">
<rect x="10" y="70" width="100" height="50" rx="10" class="y"/><text x="60" y="92" class="th" text-anchor="middle">Tarmen</text><text x="60" y="110" class="ts" text-anchor="middle">duodenum</text>
<rect x="150" y="70" width="100" height="50" rx="10" class="r"/><text x="200" y="92" class="th" text-anchor="middle">Blodet</text><text x="200" y="110" class="ts" text-anchor="middle">transferrin</text>
<rect x="290" y="10" width="100" height="50" rx="10" class="b"/><text x="340" y="32" class="th" text-anchor="middle">Leveren</text><text x="340" y="50" class="ts" text-anchor="middle">ferritin (lager)</text>
<rect x="290" y="130" width="100" height="50" rx="10" class="r"/><text x="340" y="152" class="th" text-anchor="middle">Beinmarg</text><text x="340" y="170" class="ts" text-anchor="middle">hemoglobin</text>
<path d="M112 95 H146" class="ln" marker-end="url(#ah)"/><path d="M252 85 L286 45" class="ln" marker-end="url(#ah)"/><path d="M252 105 L286 145" class="ln" marker-end="url(#ah)"/>
<text x="60" y="140" class="ts" text-anchor="middle">+ C-vitamin</text><text x="60" y="156" class="ts" text-anchor="middle">− te, kaffe, melk</text>
</svg>""",
}
