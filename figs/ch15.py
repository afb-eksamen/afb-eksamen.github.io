FIGS = {
"vaeskerom": """<svg viewBox="0 0 400 220" role="img" aria-label="Væskerommene: intracellulært og ekstracellulært">
<rect x="10" y="30" width="250" height="120" rx="10" class="b"/>
<text x="135" y="80" class="th" text-anchor="middle">Intracellulært</text><text x="135" y="100" class="ts" text-anchor="middle">2/3 · ca. 28 L · K⁺</text>
<rect x="265" y="30" width="125" height="120" rx="10" class="y"/>
<text x="327" y="62" class="th" text-anchor="middle">Ekstracellulært</text><text x="327" y="80" class="ts" text-anchor="middle">1/3 · ca. 14 L · Na⁺</text>
<line x1="265" y1="98" x2="390" y2="98" class="ln" stroke-dasharray="3 3"/>
<text x="327" y="116" class="ts" text-anchor="middle">vevsvæske ca. 11 L</text>
<line x1="265" y1="124" x2="390" y2="124" class="ln" stroke-dasharray="3 3"/>
<text x="327" y="142" class="ts" text-anchor="middle">plasma ca. 3 L, lymfe</text>
<text x="200" y="20" class="th" text-anchor="middle">70 kg: ca. 42 L vann (60 %)</text>
<path d="M240 180 H285" class="ln" marker-end="url(#ah)"/><path d="M285 195 H240" class="ln" marker-end="url(#ah)"/>
<text x="20" y="192" class="ts">vann flytter seg ved osmose</text><text x="300" y="192" class="ts">mot høyest</text><text x="300" y="206" class="ts">konsentrasjon</text>
</svg>""",
"vannbalanse": """<svg viewBox="0 0 400 220" role="img" aria-label="Vannbalansen per døgn">
<text x="100" y="20" class="th" text-anchor="middle">Inn ca. 2,5 L</text><text x="300" y="20" class="th" text-anchor="middle">Ut ca. 2,5 L</text>
<rect x="40" y="30" width="120" height="90" class="b"/><text x="100" y="80" class="ts" text-anchor="middle">drikke 1,5 L</text>
<rect x="40" y="120" width="120" height="42" class="g"/><text x="100" y="146" class="ts" text-anchor="middle">mat 0,7 L</text>
<rect x="40" y="162" width="120" height="18" class="y"/><text x="100" y="175" class="ts" text-anchor="middle">metabolsk 0,3 L</text>
<rect x="240" y="30" width="120" height="90" class="y"/><text x="300" y="80" class="ts" text-anchor="middle">urin 1,5 L</text>
<rect x="240" y="120" width="120" height="30" class="r"/><text x="300" y="140" class="ts" text-anchor="middle">hud</text>
<rect x="240" y="150" width="120" height="22" class="bx"/><text x="300" y="166" class="ts" text-anchor="middle">luftveier</text>
<rect x="240" y="172" width="120" height="8" class="g"/>
<text x="300" y="198" class="ts" text-anchor="middle">+ litt avføring</text>
<text x="200" y="214" class="tb" text-anchor="middle">Bare nyrene kan justere tapet nøyaktig</text>
</svg>""",
"adh": """<svg viewBox="0 0 400 250" role="img" aria-label="ADH-sløyfen ved høy osmolaritet">
<rect x="120" y="10" width="160" height="40" rx="10" class="y"/><text x="200" y="35" class="th" text-anchor="middle">Høy osmolaritet</text>
<rect x="270" y="80" width="125" height="50" rx="10" class="bx"/><text x="332" y="101" class="th" text-anchor="middle">Hypotalamus</text><text x="332" y="118" class="ts" text-anchor="middle">osmoreseptorer</text>
<rect x="230" y="180" width="165" height="50" rx="10" class="b"/><text x="312" y="201" class="th" text-anchor="middle">ADH fra baklappen</text><text x="312" y="218" class="ts" text-anchor="middle">hypofysen</text>
<rect x="10" y="180" width="185" height="50" rx="10" class="r"/><text x="102" y="201" class="th" text-anchor="middle">Samlerør: akvaporiner</text><text x="102" y="218" class="ts" text-anchor="middle">vann tilbake, diurese ↓</text>
<rect x="10" y="80" width="135" height="50" rx="10" class="g"/><text x="77" y="101" class="th" text-anchor="middle">Osmolariteten</text><text x="77" y="118" class="ts" text-anchor="middle">synker</text>
<path d="M282 30 Q332 30 332 76" class="ln" marker-end="url(#ah)"/>
<path d="M332 132 V176" class="ln" marker-end="url(#ah)"/>
<path d="M228 205 H199" class="ln" marker-end="url(#ah)"/>
<path d="M77 178 V134" class="ln" marker-end="url(#ah)"/>
<path d="M77 78 Q77 30 116 30" class="ln" stroke-dasharray="4 3" marker-end="url(#ah)"/>
<text x="200" y="150" class="ts" text-anchor="middle">+ tørst</text>
</svg>""",
"phskala": """<svg viewBox="0 0 400 200" role="img" aria-label="pH-skala med normalområdet i blodet">
<defs><linearGradient id="phg" x1="0" x2="1"><stop offset="0" stop-color="#d9534f"/><stop offset="0.5" stop-color="#e8e8e8"/><stop offset="1" stop-color="#2a58a8"/></linearGradient></defs>
<rect x="20" y="40" width="360" height="30" rx="6" fill="url(#phg)"/>
<text x="20" y="90" class="ts">0</text><text x="196" y="90" class="ts" text-anchor="end">7 = nøytral</text><text x="380" y="90" class="ts" text-anchor="end">14</text>
<text x="20" y="30" class="tr">surt · mye H⁺</text><text x="380" y="30" class="tb" text-anchor="end">basisk · lite H⁺</text>
<rect x="210" y="34" width="8" height="42" class="y"/>
<path d="M214 78 V110" class="ln"/><text x="214" y="126" class="th" text-anchor="middle">blod 7,35–7,45</text>
<text x="120" y="160" class="tr" text-anchor="middle">acidose &lt; 7,35</text><text x="300" y="160" class="tb" text-anchor="middle">alkalose &gt; 7,45</text>
<text x="200" y="190" class="ts" text-anchor="middle">CO₂ + H₂O ⇌ H₂CO₃ ⇌ H⁺ + HCO₃⁻</text>
</svg>""",
"syrebase": """<svg viewBox="0 0 400 230" role="img" aria-label="Lunger og nyrer i pH-reguleringen">
<rect x="70" y="10" width="260" height="40" rx="10" class="bx"/><text x="200" y="35" class="th" text-anchor="middle">CO₂ + H₂O ⇌ H₂CO₃ ⇌ H⁺ + HCO₃⁻</text>
<rect x="10" y="90" width="170" height="70" rx="10" class="b"/><text x="95" y="112" class="th" text-anchor="middle">Lungene (minutter)</text><text x="95" y="130" class="ts" text-anchor="middle">styrer CO₂</text><text x="95" y="146" class="ts" text-anchor="middle">acidose → mer ventilasjon</text>
<rect x="220" y="90" width="170" height="70" rx="10" class="y"/><text x="305" y="112" class="th" text-anchor="middle">Nyrene (timer–døgn)</text><text x="305" y="130" class="ts" text-anchor="middle">styrer H⁺ og HCO₃⁻</text><text x="305" y="146" class="ts" text-anchor="middle">acidose → H⁺ ut, HCO₃⁻ inn</text>
<path d="M100 52 V86" class="lb" marker-end="url(#ah)"/><path d="M290 52 V86" class="ln" marker-end="url(#ah)"/>
<rect x="110" y="180" width="180" height="40" rx="10" class="g"/><text x="200" y="198" class="th" text-anchor="middle">Buffere (sekunder)</text><text x="200" y="213" class="ts" text-anchor="middle">HCO₃⁻ binder H⁺</text>
</svg>""",
}
