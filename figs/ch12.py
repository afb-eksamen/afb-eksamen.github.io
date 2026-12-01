FIGS = {
"blodror": """<svg viewBox="0 0 400 240" role="img" aria-label="Blodprøverør som har stått: plasma, buffy coat og erytrocytter">
<path d="M150 20 H210 V200 Q210 225 180 225 Q150 225 150 200z" class="bx"/>
<rect x="151" y="40" width="58" height="88" class="y"/>
<rect x="151" y="128" width="58" height="6" class="bx"/>
<path d="M151 134 H209 V200 Q209 224 180 224 Q151 224 151 200z" class="r"/>
<path d="M214 84 H240" class="ln"/><text x="246" y="80" class="th">Plasma ca. 55 %</text><text x="246" y="96" class="ts">vann, proteiner, salter</text>
<path d="M214 131 H240" class="ln"/><text x="246" y="135" class="th">Hvite + blodplater</text><text x="246" y="151" class="ts">tynt hvitt lag, under 1 %</text>
<path d="M214 180 H240" class="ln"/><text x="246" y="184" class="tr">Erytrocytter ca. 45 %</text><text x="246" y="200" class="ts">= hematokrit</text>
<text x="20" y="120" class="ts">tyngst nederst ↓</text>
</svg>""",
"gasstransport": """<svg viewBox="0 0 400 220" role="img" aria-label="Fordeling av O2- og CO2-transport i blodet">
<text x="10" y="30" class="th">O₂</text>
<rect x="50" y="15" width="325" height="26" class="r"/><rect x="375" y="15" width="5" height="26" class="y"/>
<text x="60" y="33" class="th">98,5 % bundet til hemoglobin (jern)</text>
<text x="380" y="58" class="ts" text-anchor="end">1,5 % løst i plasma</text>
<text x="10" y="110" class="th">CO₂</text>
<rect x="50" y="95" width="231" height="26" class="b"/><rect x="281" y="95" width="76" height="26" class="r"/><rect x="357" y="95" width="23" height="26" class="y"/>
<text x="60" y="113" class="th">70 % som HCO₃⁻</text><text x="319" y="113" class="th" text-anchor="middle">23 % Hb</text>
<text x="380" y="138" class="ts" text-anchor="end">7 % løst</text>
<rect x="30" y="160" width="340" height="44" rx="10" class="bx"/>
<text x="200" y="187" class="th" text-anchor="middle">CO₂ + H₂O ⇌ H₂CO₃ ⇌ H⁺ + HCO₃⁻</text>
</svg>""",
"epo": """<svg viewBox="0 0 400 250" role="img" aria-label="EPO-sløyfen for erytrocyttproduksjon">
<rect x="120" y="10" width="160" height="44" rx="10" class="y"/><text x="200" y="37" class="th" text-anchor="middle">Lavt O₂ i blodet</text>
<rect x="270" y="100" width="120" height="50" rx="10" class="bx"/><text x="330" y="122" class="th" text-anchor="middle">Nyrene</text><text x="330" y="140" class="ts" text-anchor="middle">skiller ut EPO</text>
<rect x="140" y="190" width="120" height="50" rx="10" class="r"/><text x="200" y="212" class="th" text-anchor="middle">Rød beinmarg</text><text x="200" y="230" class="ts" text-anchor="middle">flere erytrocytter</text>
<rect x="10" y="100" width="120" height="50" rx="10" class="g"/><text x="70" y="122" class="th" text-anchor="middle">O₂ øker</text><text x="70" y="140" class="ts" text-anchor="middle">EPO faller</text>
<path d="M282 34 Q330 40 330 96" class="ln" marker-end="url(#ah)"/>
<path d="M330 152 Q330 214 264 214" class="ln" marker-end="url(#ah)"/>
<path d="M136 214 Q70 214 70 154" class="ln" marker-end="url(#ah)"/>
<path d="M70 98 Q70 34 116 32" class="ln" stroke-dasharray="4 3" marker-end="url(#ah)"/>
<text x="200" y="130" class="ts" text-anchor="middle">negativ</text><text x="200" y="145" class="ts" text-anchor="middle">tilbakekobling</text>
</svg>""",
"erylivslop": """<svg viewBox="0 0 400 250" role="img" aria-label="Erytrocyttens livsløp fra beinmarg til bilirubin">
<rect x="10" y="10" width="110" height="44" rx="10" class="r"/><text x="65" y="30" class="th" text-anchor="middle">Beinmarg</text><text x="65" y="46" class="ts" text-anchor="middle">erytroblast</text>
<rect x="145" y="10" width="110" height="44" rx="10" class="r"/><text x="200" y="30" class="th" text-anchor="middle">Blodet</text><text x="200" y="46" class="ts" text-anchor="middle">uten kjerne</text>
<rect x="280" y="10" width="110" height="44" rx="10" class="bx"/><text x="335" y="30" class="th" text-anchor="middle">Milten</text><text x="335" y="46" class="ts" text-anchor="middle">makrofager</text>
<path d="M122 32 H141" class="ln" marker-end="url(#ah)"/><path d="M257 32 H276" class="ln" marker-end="url(#ah)"/>
<text x="200" y="72" class="ts" text-anchor="middle">ca. 120 dager</text>
<path d="M335 56 V90 H260" class="ln" marker-end="url(#ah)"/>
<rect x="150" y="76" width="106" height="30" rx="8" class="y"/><text x="203" y="96" class="th" text-anchor="middle">Hemoglobin</text>
<path d="M175 108 L80 140" class="ln" marker-end="url(#ah)"/><path d="M230 108 L300 140" class="ln" marker-end="url(#ah)"/>
<text x="40" y="160" class="th">Jern</text><text x="40" y="176" class="ts">gjenbrukes</text>
<rect x="250" y="144" width="140" height="36" rx="8" class="y"/><text x="320" y="167" class="th" text-anchor="middle">Bilirubin (fettløselig)</text>
<path d="M320 182 V200" class="ln" marker-end="url(#ah)"/>
<rect x="210" y="204" width="180" height="40" rx="8" class="g"/><text x="300" y="222" class="th" text-anchor="middle">Leveren konjugerer</text><text x="300" y="238" class="ts" text-anchor="middle">vannløselig → gallen</text>
</svg>""",
"hemostase": """<svg viewBox="0 0 400 230" role="img" aria-label="Hemostasens tre trinn og fibrinolyse">
<rect x="5" y="20" width="120" height="60" rx="10" class="r"/><text x="65" y="44" class="th" text-anchor="middle">1 Vaso-</text><text x="65" y="62" class="th" text-anchor="middle">konstriksjon</text>
<rect x="140" y="20" width="120" height="60" rx="10" class="y"/><text x="200" y="44" class="th" text-anchor="middle">2 Blodplate-</text><text x="200" y="62" class="th" text-anchor="middle">plugg</text>
<rect x="275" y="20" width="120" height="60" rx="10" class="b"/><text x="335" y="44" class="th" text-anchor="middle">3 Koagulasjon</text><text x="335" y="62" class="ts" text-anchor="middle">fibrinnett</text>
<path d="M126 50 H136" class="ln" marker-end="url(#ah)"/><path d="M261 50 H271" class="ln" marker-end="url(#ah)"/>
<text x="65" y="100" class="ts" text-anchor="middle">glatt muskel,</text><text x="65" y="114" class="ts" text-anchor="middle">endotelin</text>
<text x="200" y="100" class="ts" text-anchor="middle">kollagen aktiverer</text><text x="200" y="114" class="ts" text-anchor="middle">trombocytter</text>
<text x="335" y="100" class="ts" text-anchor="middle">trombin:</text><text x="335" y="114" class="ts" text-anchor="middle">fibrinogen → fibrin</text>
<path d="M70 134 H330" class="ln" stroke-dasharray="4 3"/>
<text x="20" y="150" class="ts">primær hemostase</text><text x="325" y="150" class="ts" text-anchor="end">sekundær</text>
<rect x="100" y="172" width="200" height="48" rx="10" class="g"/><text x="200" y="193" class="th" text-anchor="middle">Fibrinolyse</text><text x="200" y="210" class="ts" text-anchor="middle">plasmin løser opp fibrin</text>
<path d="M335 82 V196 H304" class="ln" marker-end="url(#ah)"/>
</svg>""",
"lipoproteiner": """<svg viewBox="0 0 400 230" role="img" aria-label="Lipoproteinenes transportveier">
<rect x="10" y="90" width="100" height="50" rx="10" class="y"/><text x="60" y="120" class="th" text-anchor="middle">Tarmen</text>
<rect x="150" y="90" width="100" height="50" rx="10" class="r"/><text x="200" y="120" class="th" text-anchor="middle">Leveren</text>
<rect x="290" y="90" width="100" height="50" rx="10" class="b"/><text x="340" y="112" class="th" text-anchor="middle">Cellene</text><text x="340" y="128" class="ts" text-anchor="middle">vevet</text>
<path d="M60 88 Q120 -10 300 88" class="ln" marker-end="url(#ah)"/><text x="150" y="22" class="th">kylomikroner</text>
<path d="M252 104 H286" class="lr" marker-end="url(#ah)"/><text x="270" y="162" class="tr" text-anchor="middle">VLDL, LDL</text>
<path d="M340 142 Q290 250 200 144" class="lb" marker-end="url(#ah)"/><text x="395" y="240" class="tb" text-anchor="end">HDL hjem til leveren</text>
<text x="10" y="226" class="ts">Frakter også vitamin A, D, E og K</text>
</svg>""",
"ab0": """<svg viewBox="0 0 400 210" role="img" aria-label="AB0-blodtypene med antigener og antistoffer">
<g><circle cx="55" cy="60" r="32" class="r"/><path d="M55 22 l-6 -10 h12z M90 60 l10 -6 v12z M20 60 l-10 -6 v12z" class="fr"/>
<text x="55" y="66" class="th" text-anchor="middle">A</text><text x="55" y="115" class="ts" text-anchor="middle">antigen A</text><text x="55" y="132" class="tb" text-anchor="middle">anti-B</text></g>
<g><circle cx="150" cy="60" r="32" class="r"/><rect x="144" y="16" width="12" height="10" class="fb"/><rect x="182" y="54" width="10" height="12" class="fb"/><rect x="108" y="54" width="10" height="12" class="fb"/>
<text x="150" y="66" class="th" text-anchor="middle">B</text><text x="150" y="115" class="ts" text-anchor="middle">antigen B</text><text x="150" y="132" class="tb" text-anchor="middle">anti-A</text></g>
<g><circle cx="245" cy="60" r="32" class="r"/><path d="M245 22 l-6 -10 h12z" class="fr"/><rect x="277" y="54" width="10" height="12" class="fb"/><path d="M210 60 l-10 -6 v12z" class="fr"/>
<text x="245" y="66" class="th" text-anchor="middle">AB</text><text x="245" y="115" class="ts" text-anchor="middle">A og B</text><text x="245" y="132" class="tb" text-anchor="middle">ingen</text></g>
<g><circle cx="340" cy="60" r="32" class="r"/>
<text x="340" y="66" class="th" text-anchor="middle">0</text><text x="340" y="115" class="ts" text-anchor="middle">ingen antigener</text><text x="340" y="132" class="tb" text-anchor="middle">anti-A og anti-B</text></g>
<text x="10" y="170" class="ts">trekant = antigen A · firkant = antigen B · blå tekst = antistoff i plasma</text>
<text x="10" y="192" class="th">Erytrocytter: 0 Rh− gir til alle · AB Rh+ tar fra alle</text>
</svg>""",
"rhesus": """<svg viewBox="0 0 400 220" role="img" aria-label="RhD-immunisering over to svangerskap">
<rect x="10" y="10" width="180" height="120" rx="12" class="bx"/><text x="100" y="30" class="th" text-anchor="middle">1. svangerskap</text>
<circle cx="60" cy="80" r="26" class="b"/><text x="60" y="84" class="ts" text-anchor="middle">mor Rh−</text>
<circle cx="140" cy="80" r="20" class="r"/><text x="140" y="84" class="ts" text-anchor="middle">Rh+</text>
<text x="100" y="122" class="ts" text-anchor="middle">fødsel: fosterblod → mor</text>
<rect x="210" y="10" width="180" height="120" rx="12" class="bx"/><text x="300" y="30" class="th" text-anchor="middle">2. svangerskap</text>
<circle cx="260" cy="80" r="26" class="b"/><text x="260" y="84" class="ts" text-anchor="middle">anti-D</text>
<circle cx="340" cy="80" r="20" class="r"/><text x="340" y="84" class="ts" text-anchor="middle">Rh+</text>
<path d="M288 80 H316" class="lr" marker-end="url(#ah)"/>
<text x="300" y="122" class="tr" text-anchor="middle">IgG krysser morkaken</text>
<text x="200" y="160" class="th" text-anchor="middle">→ hemolyse og blodmangel hos fosteret</text>
<text x="200" y="185" class="ts" text-anchor="middle">AB0-antistoffer er IgM og krysser ikke morkaken</text>
<text x="200" y="205" class="tb" text-anchor="middle">Forebygges med anti-D-profylakse</text>
</svg>""",
}
