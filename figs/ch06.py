FIGS = {
"aksjonspotensial": """<svg viewBox="0 0 400 240" role="img" aria-label="Aksjonspotensialets forløp">
<line x1="50" y1="20" x2="50" y2="210" class="ln"/><line x1="50" y1="210" x2="390" y2="210" class="ln" marker-end="url(#ah)"/>
<text x="44" y="44" class="ts" text-anchor="end">+30</text><text x="44" y="104" class="ts" text-anchor="end">0</text><text x="44" y="150" class="ts" text-anchor="end">−55</text><text x="44" y="174" class="ts" text-anchor="end">−70</text>
<line x1="50" y1="146" x2="390" y2="146" class="ln" stroke-dasharray="3 4"/><text x="388" y="140" class="ts" text-anchor="end">terskel</text>
<path d="M50 170 H110 L130 146 C 140 60, 150 40, 160 40 C 172 40, 180 120, 196 186 C 210 196, 240 174, 270 170 H390" class="lr"/>
<text x="84" y="66" class="tr">Na⁺ inn</text><text x="70" y="84" class="ts">depolarisering</text>
<text x="196" y="66" class="tb">K⁺ ut</text><text x="196" y="84" class="ts">repolarisering</text>
<text x="210" y="226" class="ts">hyperpolarisering</text><text x="330" y="194" class="ts">hvile</text>
</svg>""",
"synapse": """<svg viewBox="0 0 400 250" role="img" aria-label="Synapse med vesikler, spalte og reseptorer">
<path d="M60 10 V90 Q60 140 120 140 H280 Q340 140 340 90 V10" class="b"/>
<text x="200" y="34" class="th" text-anchor="middle">Presynaptisk nerveende</text>
<circle cx="130" cy="90" r="14" class="y"/><circle cx="170" cy="76" r="14" class="y"/><circle cx="220" cy="96" r="14" class="y"/><circle cx="268" cy="84" r="14" class="y"/>
<text x="290" y="64" class="ts">vesikler</text>
<path d="M330 120 l20 -10" class="lr"/><text x="350" y="104" class="tr">Ca²⁺</text>
<text x="10" y="164" class="ts">synapsespalte</text>
<g class="fr"><circle cx="160" cy="158" r="3"/><circle cx="190" cy="164" r="3"/><circle cx="210" cy="156" r="3"/><circle cx="236" cy="166" r="3"/></g>
<path d="M40 180 H360 V240 H40z" class="r"/>
<rect x="150" y="174" width="14" height="14" rx="3" class="g"/><rect x="200" y="174" width="14" height="14" rx="3" class="g"/><rect x="250" y="174" width="14" height="14" rx="3" class="g"/>
<text x="200" y="216" class="th" text-anchor="middle">Postsynaptisk celle</text><text x="200" y="232" class="ts" text-anchor="middle">reseptorer åpner ionekanaler</text>
</svg>""",
"refleksbue": """<svg viewBox="0 0 400 260" role="img" aria-label="Refleksbue for tilbaketrekningsrefleksen">
<ellipse cx="290" cy="120" rx="80" ry="70" class="bx"/>
<path d="M260 80 q30 30 0 80 h60 q-30 -50 0 -80z" class="y"/>
<text x="290" y="210" class="ts" text-anchor="middle">ryggmargen</text>
<circle cx="250" cy="60" r="8" class="b"/><text x="230" y="40" class="ts">spinalganglion</text>
<path d="M20 70 H242" class="lb" marker-end="url(#ah)"/><path d="M258 60 Q290 70 290 110" class="lb"/>
<circle cx="290" cy="120" r="5" class="fm"/>
<path d="M290 130 Q290 170 250 180 H40" class="lr" marker-end="url(#ah)"/>
<rect x="4" y="54" width="34" height="34" rx="6" class="y"/><text x="21" y="104" class="ts" text-anchor="middle">hud</text>
<rect x="4" y="164" width="34" height="34" rx="6" class="r"/><text x="21" y="216" class="ts" text-anchor="middle">muskel</text>
<text x="50" y="62" class="tb">1–2 sensorisk inn</text>
<text x="300" y="124" class="ts">3 synapse</text>
<text x="50" y="172" class="tr">4–5 motorisk ut</text>
</svg>""",
"hjernebark": """<svg viewBox="0 0 400 250" role="img" aria-label="Hjernens fire lapper og barkområder">
<path d="M40 150 C 20 80, 90 20, 190 20 C 300 20, 370 70, 360 140 C 352 180, 320 196, 280 196 L 120 196 C 70 196, 48 180, 40 150z" class="bx"/>
<path d="M186 22 C 196 80, 176 120, 170 190" class="ln" stroke-dasharray="4 4"/>
<path d="M60 160 C 120 140, 210 150, 260 190" class="ln" stroke-dasharray="4 4"/>
<path d="M300 40 C 290 100, 300 150, 330 186" class="ln" stroke-dasharray="4 4"/>
<path d="M172 26 C 182 80, 162 120, 158 186" class="lr" stroke-width="6" opacity=".5"/><path d="M200 24 C 210 80, 190 120, 184 186" class="lb" stroke-width="6" opacity=".5"/>
<text x="92" y="90" class="th">Frontal</text><text x="220" y="80" class="th">Parietal</text><text x="320" y="120" class="th">Occ.</text><text x="150" y="176" class="th">Temporal</text>
<text x="70" y="140" class="ts">Broca</text><text x="230" y="160" class="ts">Wernicke</text><text x="316" y="140" class="ts">syn</text>
<ellipse cx="300" cy="222" rx="40" ry="20" class="bx"/><text x="300" y="227" class="ts" text-anchor="middle">lillehjernen</text>
<text x="10" y="236" class="tr">motorisk bark</text><text x="110" y="236" class="tb">sensorisk bark</text>
</svg>""",
"hinner": """<svg viewBox="0 0 400 230" role="img" aria-label="Hjernehinnene og rommene mellom dem">
<rect x="4" y="4" width="392" height="36" class="bx"/><text x="14" y="28" class="th">Knokkel</text>
<text x="14" y="58" class="ts">epiduralrom (bedøvelse)</text>
<rect x="4" y="66" width="392" height="26" class="r"/><text x="14" y="84" class="th">Dura mater</text>
<text x="14" y="106" class="ts">subduralrom</text>
<rect x="4" y="112" width="392" height="18" class="y"/><text x="14" y="126" class="th">Araknoidea</text>
<rect x="4" y="132" width="392" height="40" class="b"/><text x="14" y="157" class="tb">Subaraknoidalrom: cerebrospinalvæske</text>
<rect x="4" y="174" width="392" height="10" class="g"/><text x="300" y="183" class="ts">Pia mater</text>
<rect x="4" y="186" width="392" height="40" class="bx"/><text x="14" y="211" class="th">Hjernen / ryggmargen</text>
</svg>""",
"autonom": """<svg viewBox="0 0 400 230" role="img" aria-label="Sympatisk og parasympatisk">
<rect x="4" y="4" width="190" height="222" rx="12" class="r"/><text x="99" y="30" class="th" text-anchor="middle">Sympatisk</text><text x="99" y="48" class="ts" text-anchor="middle">kamp og flukt · T1–L2</text>
<rect x="206" y="4" width="190" height="222" rx="12" class="b"/><text x="301" y="30" class="th" text-anchor="middle">Parasympatisk</text><text x="301" y="48" class="ts" text-anchor="middle">hvile · hjernestamme, S2–S4</text>
<g class="t">
<text x="20" y="80">Pupiller utvides</text><text x="20" y="104">Puls og kraft opp</text><text x="20" y="128">Bronkier utvides</text><text x="20" y="152">Fordøyelse hemmes</text><text x="20" y="176">Svette, adrenalin</text>
<text x="222" y="80">Pupiller små</text><text x="222" y="104">Puls ned</text><text x="222" y="128">Bronkier smale</text><text x="222" y="152">Fordøyelse stimuleres</text><text x="222" y="176">Blæren tømmes</text></g>
<text x="20" y="210" class="tr">noradrenalin</text><text x="222" y="210" class="tb">acetylkolin</text>
</svg>""",
}
