FIGS = {
"hjertet": """<svg viewBox="0 0 400 260" role="img" aria-label="Skjematisk hjerte med fire kamre og blodets vei">
<rect x="60" y="60" width="130" height="70" rx="12" class="b"/><text x="125" y="92" class="th" text-anchor="middle">Høyre atrium</text>
<rect x="210" y="60" width="130" height="70" rx="12" class="r"/><text x="275" y="92" class="th" text-anchor="middle">Venstre atrium</text>
<rect x="60" y="140" width="130" height="100" rx="12" class="b"/><text x="125" y="186" class="th" text-anchor="middle">Høyre</text><text x="125" y="204" class="th" text-anchor="middle">ventrikkel</text>
<path d="M210 140 H340 V200 Q340 250 270 250 Q210 240 210 200z" class="r" stroke-width="3"/><text x="275" y="186" class="th" text-anchor="middle">Venstre</text><text x="275" y="204" class="th" text-anchor="middle">ventrikkel</text>
<line x1="200" y1="60" x2="200" y2="245" class="ln" stroke-width="4"/><text x="200" y="256" class="ts" text-anchor="middle">septum</text>
<rect x="100" y="131" width="50" height="8" class="y"/><rect x="250" y="131" width="50" height="8" class="y"/>
<text x="20" y="136" class="ts">trikuspidal</text><text x="306" y="136" class="ts">mitral</text>
<path d="M30 40 H100 V58" class="lb" marker-end="url(#ah)"/><text x="4" y="32" class="tb">v. cava</text>
<path d="M150 58 V20 H190" class="lb" marker-end="url(#ah)"/><text x="150" y="14" class="tb">til lungene</text>
<path d="M370 20 H300 V58" class="lr" marker-end="url(#ah)"/><text x="306" y="14" class="tr">fra lungene</text>
<path d="M250 58 V36 H230" class="lr" marker-end="url(#ah)"/><text x="210" y="46" class="tr" text-anchor="end">aorta</text>
</svg>""",
"ledning": """<svg viewBox="0 0 400 260" role="img" aria-label="Hjertets ledningssystem">
<path d="M60 40 H340 V180 Q340 250 200 250 Q60 250 60 180z" class="bx"/>
<line x1="60" y1="120" x2="340" y2="120" class="ln" stroke-dasharray="4 3"/><text x="346" y="124" class="ts">anulus</text>
<circle cx="110" cy="64" r="12" class="r"/><text x="128" y="60" class="tr">1 sinusknuten</text>
<path d="M118 74 Q150 100 190 110" class="lr" stroke-dasharray="3 3"/>
<circle cx="194" cy="110" r="9" class="y"/><text x="214" y="104" class="th">2 AV-knuten</text>
<path d="M194 120 V150" class="lr" stroke-width="4"/><text x="214" y="142" class="th">3 His-bunten</text>
<path d="M194 150 Q150 190 140 230 M194 150 Q240 190 250 230" class="lr" stroke-width="3"/><text x="270" y="166" class="ts">4 ledningsgrener</text>
<path d="M140 230 Q100 220 80 180 M250 230 Q300 220 320 180" class="lr" stroke-width="1.5"/><text x="150" y="208" class="ts" text-anchor="middle">5 Purkinje</text>
</svg>""",
"ekg": """<svg viewBox="0 0 400 200" role="img" aria-label="EKG med P, QRS og T">
<path d="M10 130 H60 Q75 105 90 130 H120 L128 140 L140 40 L152 150 L160 130 H200 Q230 90 260 130 H390" class="lr"/>
<text x="75" y="98" class="th" text-anchor="middle">P</text><text x="140" y="32" class="th" text-anchor="middle">QRS</text><text x="230" y="84" class="th" text-anchor="middle">T</text>
<text x="75" y="166" class="ts" text-anchor="middle">atrier</text><text x="75" y="182" class="ts" text-anchor="middle">depol.</text>
<text x="140" y="174" class="ts" text-anchor="middle">ventrikler depol.</text>
<text x="230" y="166" class="ts" text-anchor="middle">ventrikler</text><text x="230" y="182" class="ts" text-anchor="middle">repol.</text>
<line x1="90" y1="140" x2="124" y2="140" class="lb" stroke-width="3"/><text x="106" y="156" class="tb" text-anchor="middle">AV</text>
</svg>""",
}
