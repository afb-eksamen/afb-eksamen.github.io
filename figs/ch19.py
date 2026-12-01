FIGS = {
"hud": """<svg viewBox="0 0 400 270" role="img" aria-label="Hudens tre lag med strukturer">
<rect x="20" y="30" width="250" height="14" class="y"/>
<rect x="20" y="44" width="250" height="36" class="r" opacity="0.6"/>
<rect x="20" y="80" width="250" height="100" class="bx"/>
<rect x="20" y="180" width="250" height="80" class="y" opacity="0.5"/>
<circle cx="60" cy="210" r="12" class="y"/><circle cx="90" cy="225" r="12" class="y"/><circle cx="125" cy="208" r="12" class="y"/><circle cx="220" cy="225" r="12" class="y"/>
<path d="M170 10 V150" class="ln" stroke-width="3"/><ellipse cx="170" cy="155" rx="10" ry="14" class="r"/>
<ellipse cx="190" cy="110" rx="12" ry="8" class="g"/>
<path d="M90 30 V120 Q80 140 100 145 Q115 140 100 125" class="lb" fill="none"/>
<path d="M30 130 Q80 120 130 135 Q180 150 260 130" class="lr" fill="none"/>
<path d="M230 100 l8 -10 l8 10 l8 -10" class="ln" fill="none"/>
<text x="280" y="42" class="th">Epidermis</text><text x="280" y="58" class="ts">hornlag, keratin,</text><text x="280" y="72" class="ts">melanin, ingen blod</text>
<text x="280" y="110" class="th">Dermis</text><text x="280" y="126" class="ts">bindevev, blodårer,</text><text x="280" y="140" class="ts">nerver, reseptorer,</text><text x="280" y="154" class="ts">kjertler, hårsekker</text>
<text x="280" y="216" class="th">Subcutis</text><text x="280" y="232" class="ts">fettvev</text>
<text x="176" y="22" class="ts">hår</text><text x="200" y="104" class="ts">talg</text><text x="66" y="160" class="tb">svette</text>
</svg>""",
"barriere": """<svg viewBox="0 0 400 230" role="img" aria-label="Hudens barrierer mot mikrober">
<rect x="20" y="110" width="360" height="22" class="y"/><rect x="20" y="132" width="360" height="80" class="r" opacity="0.5"/>
<text x="30" y="126" class="th">hornlag med keratin</text><text x="30" y="170" class="ts">tette celler i flerlaget plateepitel</text>
<circle cx="70" cy="70" r="9" class="g"/><circle cx="95" cy="62" r="9" class="g"/><circle cx="82" cy="88" r="9" class="g"/>
<text x="40" y="40" class="th">normalflora</text><text x="40" y="54" class="ts">utkonkurrerer</text>
<path d="M300 40 L300 104" class="lr" marker-end="url(#ah)"/><path d="M290 96 L310 112 M310 96 L290 112" class="lr" stroke-width="3"/>
<text x="250" y="30" class="tr">patogen stoppes</text>
<text x="150" y="60" class="th">pH ca. 5,5</text><text x="150" y="76" class="ts">surt</text>
<text x="150" y="98" class="ts">talg: vannavstøtende</text>
<text x="200" y="200" class="ts" text-anchor="middle">hindrer også væsketap · melanin mot UV</text>
</svg>""",
"kjertler": """<svg viewBox="0 0 400 230" role="img" aria-label="Eksokrin og endokrin kjertel">
<rect x="10" y="20" width="180" height="20" class="y"/><text x="100" y="35" class="ts" text-anchor="middle">overflate / hulrom</text>
<path d="M100 42 V110" class="ln" stroke-width="6"/>
<circle cx="100" cy="135" r="28" class="g"/>
<path d="M100 104 V46" class="lb" marker-end="url(#ah)"/>
<text x="100" y="190" class="th" text-anchor="middle">Eksokrin</text><text x="100" y="206" class="ts" text-anchor="middle">sekret via gang</text><text x="100" y="220" class="ts" text-anchor="middle">svette, talg, spytt</text>
<circle cx="300" cy="100" r="34" class="r"/>
<path d="M240 160 Q300 140 360 160" class="lr" stroke-width="10" fill="none" opacity="0.6"/>
<path d="M300 136 V156" class="lr" marker-end="url(#ah)"/>
<text x="300" y="104" class="ts" text-anchor="middle">ingen gang</text>
<text x="300" y="190" class="th" text-anchor="middle">Endokrin</text><text x="300" y="206" class="ts" text-anchor="middle">hormoner rett i blodet</text><text x="300" y="220" class="ts" text-anchor="middle">skjoldkjertel, binyrer</text>
</svg>""",
}
