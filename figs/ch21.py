FIGS = {
"endeplate": """<svg viewBox="0 0 400 250" role="img" aria-label="Nevromuskulær synapse">
<path d="M20 40 H170 Q200 40 200 70 V90 Q200 110 170 110 H20" class="g"/>
<circle cx="170" cy="62" r="7" class="y"/><circle cx="185" cy="80" r="7" class="y"/><circle cx="168" cy="92" r="7" class="y"/>
<rect x="20" y="140" width="360" height="90" rx="10" class="r"/>
<rect x="150" y="136" width="90" height="8" class="b"/>
<circle cx="190" cy="123" r="3" class="fm"/><circle cx="205" cy="128" r="3" class="fm"/><circle cx="180" cy="130" r="3" class="fm"/>
<text x="30" y="30" class="th">motorisk nerveende</text><text x="30" y="74" class="ts">1 AP · 2 Ca²⁺ inn</text><text x="30" y="94" class="ts">3 eksocytose</text>
<text x="215" y="110" class="ts">4 AK diffunderer</text>
<text x="250" y="134" class="tb">5 reseptorer</text>
<text x="30" y="166" class="th">muskelcelle (sarkolemma)</text>
<text x="30" y="186" class="ts">6 Na⁺ inn → AP · 7 Ca²⁺ fra SR</text>
<text x="30" y="206" class="ts">8 myosin drar aktin (ATP) · 9 AKE spalter AK</text>
</svg>""",
"sarkomer": """<svg viewBox="0 0 400 220" role="img" aria-label="Aktin og myosin i avslappet og kontrahert sarkomer">
<text x="10" y="20" class="th">Avslappet</text>
<line x1="20" y1="35" x2="20" y2="95" class="ln" stroke-width="4"/><line x1="380" y1="35" x2="380" y2="95" class="ln" stroke-width="4"/>
<path d="M20 45 H150 M20 85 H150 M380 45 H250 M380 85 H250" class="lb" stroke-width="3"/>
<rect x="120" y="58" width="160" height="14" rx="6" class="r"/>
<text x="10" y="130" class="th">Kontrahert</text>
<line x1="80" y1="145" x2="80" y2="205" class="ln" stroke-width="4"/><line x1="320" y1="145" x2="320" y2="205" class="ln" stroke-width="4"/>
<path d="M80 155 H195 M80 195 H195 M320 155 H205 M320 195 H205" class="lb" stroke-width="3"/>
<rect x="120" y="168" width="160" height="14" rx="6" class="r"/>
<text x="300" y="20" class="tb">aktin</text><text x="300" y="120" class="tr">myosin</text>
<text x="200" y="216" class="ts" text-anchor="middle">trådene glir forbi hverandre · ATP + Ca²⁺</text>
</svg>""",
"muskler": """<svg viewBox="0 0 400 320" role="img" aria-label="Viktige skjelettmuskler forfra og bakfra">
<g>
<circle cx="100" cy="30" r="18" class="bx"/>
<path d="M70 55 H130 L135 150 H65z" class="bx"/>
<rect x="72" y="58" width="56" height="26" rx="8" class="r"/>
<circle cx="62" cy="62" r="11" class="y"/><circle cx="138" cy="62" r="11" class="y"/>
<rect x="52" y="76" width="14" height="50" rx="6" class="b"/><rect x="134" y="76" width="14" height="50" rx="6" class="b"/>
<rect x="88" y="90" width="24" height="55" rx="6" class="g"/>
<rect x="70" y="155" width="26" height="80" rx="8" class="r"/><rect x="104" y="155" width="26" height="80" rx="8" class="r"/>
<text x="100" y="312" class="th" text-anchor="middle">Forfra</text>
</g>
<g transform="translate(-30 0)">
<circle cx="300" cy="30" r="18" class="bx"/>
<path d="M270 55 H330 L335 150 H265z" class="bx"/>
<path d="M280 52 L320 52 L300 95z" class="y"/>
<path d="M272 90 L300 140 L328 90 L330 120 L300 150 L270 120z" class="b"/>
<rect x="252" y="76" width="14" height="50" rx="6" class="r"/><rect x="334" y="76" width="14" height="50" rx="6" class="r"/>
<rect x="268" y="150" width="64" height="26" rx="10" class="g"/>
<rect x="270" y="180" width="26" height="60" rx="8" class="y"/><rect x="304" y="180" width="26" height="60" rx="8" class="y"/>
<rect x="272" y="250" width="22" height="45" rx="8" class="r"/><rect x="306" y="250" width="22" height="45" rx="8" class="r"/>
<text x="300" y="312" class="th" text-anchor="middle">Bakfra</text>
</g>
<text x="150" y="72" class="ts">deltoideus</text>
<text x="150" y="40" class="ts">pectoralis</text><path d="M148 38 L120 66" class="ln"/>
<text x="2" y="110" class="ts">biceps</text>
<text x="150" y="120" class="ts">rectus abd.</text><path d="M148 118 L112 118" class="ln"/>
<text x="150" y="200" class="ts">quadriceps</text><path d="M148 198 L130 198" class="ln"/>
<text x="200" y="20" class="ts">trapezius</text><path d="M240 18 L262 60" class="ln"/>
<text x="320" y="100" class="ts">triceps</text>
<text x="315" y="130" class="ts">latissimus</text>
<text x="315" y="166" class="ts">gluteus</text>
<text x="315" y="210" class="ts">hamstrings</text>
<text x="315" y="275" class="ts">triceps surae</text>
</svg>""",
}
