FIGS = {
"varmetap": """<svg viewBox="0 0 400 240" role="img" aria-label="Fire måter å utveksle varme">
<circle cx="200" cy="60" r="22" class="r"/><rect x="175" y="84" width="50" height="90" rx="20" class="r"/>
<rect x="60" y="180" width="280" height="12" class="bx"/>
<path d="M228 70 l30 -10 M228 90 l34 0 M228 110 l30 10" class="lr" stroke-dasharray="4 3"/>
<text x="270" y="78" class="th">Stråling</text><text x="270" y="94" class="ts">infrarødt, uten kontakt</text>
<path d="M200 176 V188" class="lr" stroke-width="3"/>
<text x="60" y="210" class="th">Ledning</text><text x="60" y="226" class="ts">direkte kontakt (kald bakke)</text>
<path d="M30 70 H160 M30 100 H160 M30 130 H160" class="lb" marker-end="url(#ah)"/>
<text x="20" y="56" class="th">Strømning</text><text x="20" y="150" class="ts">vind og vann</text>
<circle cx="190" cy="110" r="3" class="fb"/><circle cx="205" cy="125" r="3" class="fb"/><path d="M196 104 V84 M210 120 V100" class="lb" stroke-dasharray="2 3"/>
<text x="250" y="150" class="th">Fordampning</text><text x="250" y="166" class="ts">svette, krever energi</text>
</svg>""",
"termoregulering": """<svg viewBox="0 0 400 260" role="img" aria-label="Hypotalamus regulerer temperaturen">
<rect x="130" y="10" width="140" height="50" rx="10" class="y"/><text x="200" y="32" class="th" text-anchor="middle">Hypotalamus</text><text x="200" y="50" class="ts" text-anchor="middle">termostat ca. 37 °C</text>
<text x="200" y="84" class="ts" text-anchor="middle">← termoreseptorer i hud og indre</text>
<rect x="10" y="100" width="180" height="150" rx="12" class="b"/><text x="100" y="124" class="th" text-anchor="middle">Kulde</text>
<text x="20" y="152" class="ts">• hudkar trekker seg sammen</text><text x="20" y="174" class="ts">• skjelving (somatisk)</text><text x="20" y="196" class="ts">• blek, kald hud</text><text x="20" y="218" class="ts">• holder på varmen</text>
<rect x="210" y="100" width="180" height="150" rx="12" class="r"/><text x="300" y="124" class="th" text-anchor="middle">Varme</text>
<text x="220" y="152" class="ts">• hudkar utvides</text><text x="220" y="174" class="ts">• svetting</text><text x="220" y="196" class="ts">• rød, varm hud</text><text x="220" y="218" class="ts">• kvitter seg med varme</text>
<path d="M150 62 L110 96" class="ln" marker-end="url(#ah)"/><path d="M250 62 L290 96" class="ln" marker-end="url(#ah)"/>
</svg>""",
"feber": """<svg viewBox="0 0 400 230" role="img" aria-label="Feberkurve med termostat og kroppstemperatur">
<line x1="40" y1="190" x2="390" y2="190" class="ln"/><line x1="40" y1="190" x2="40" y2="20" class="ln"/>
<text x="10" y="164" class="ts">37</text><text x="10" y="64" class="ts">39</text>
<path d="M40 160 H100 V60 H250 V160 H390" class="lb" stroke-width="2" stroke-dasharray="5 3" fill="none"/>
<path d="M40 160 H100 Q150 160 170 70 L250 62 Q280 64 300 140 Q320 160 390 160" class="lr" stroke-width="3" fill="none"/>
<text x="104" y="52" class="tb">termostat</text><text x="300" y="100" class="tr">kropp</text>
<text x="70" y="210" class="ts">skjelving, blek hud</text><text x="260" y="210" class="ts">svette, rød hud</text>
<text x="130" y="140" class="ts">fryser</text><text x="315" y="128" class="ts">svetter</text>
</svg>""",
}
