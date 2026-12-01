PL = lambda x, y, up: (f'<circle cx="{x}" cy="{y}" r="6" class="b"/>' +
    (f'<path d="M{x-2} {y+6} v18 M{x+2} {y+6} v18" class="lb" stroke-width="1.4"/>' if up else f'<path d="M{x-2} {y-6} v-18 M{x+2} {y-6} v-18" class="lb" stroke-width="1.4"/>'))
FIGS = {
"celle": """<svg viewBox="0 0 400 260" role="img" aria-label="Skjematisk celle med organeller">
<ellipse cx="200" cy="130" rx="190" ry="120" class="bx" stroke-width="2"/>
<circle cx="190" cy="125" r="46" class="b"/><text x="190" y="122" class="th" text-anchor="middle">Kjerne</text><text x="190" y="140" class="ts" text-anchor="middle">DNA</text>
<rect x="270" y="80" width="96" height="34" rx="17" class="r"/><text x="318" y="102" class="ts" text-anchor="middle">Mitokondrie</text>
<path d="M60 90 q20 -16 40 0 q20 16 40 0" class="lb" fill="none"/><path d="M60 104 q20 -16 40 0 q20 16 40 0" class="lb" fill="none"/>
<circle cx="70" cy="84" r="3" class="fm"/><circle cx="96" cy="94" r="3" class="fm"/><circle cx="122" cy="84" r="3" class="fm"/>
<text x="60" y="70" class="ts">Kornet ER + ribosomer</text>
<path d="M270 160 q30 -10 60 0 M274 172 q26 -8 52 0 M280 184 q20 -6 40 0" class="ln"/><text x="268" y="206" class="ts">Golgiapparat</text>
<circle cx="110" cy="175" r="16" class="y"/><text x="110" y="208" class="ts" text-anchor="middle">Lysosom</text>
<text x="200" y="232" class="ts" text-anchor="middle">Cytosol: glykolyse</text>
</svg>""",
"membran": "<svg viewBox=\"0 0 400 190\" role=\"img\" aria-label=\"Fosfolipid-dobbeltlag med protein\"><text x=\"4\" y=\"16\" class=\"ts\">Ekstracellulært (vann)</text>" + "".join(PL(20 + 24 * i, 40, True) for i in range(16) if i not in (7, 8)) + "".join(PL(20 + 24 * i, 128, False) for i in range(16) if i not in (7, 8)) + """
<rect x="184" y="30" width="42" height="110" rx="14" class="r"/><text x="205" y="160" class="tr" text-anchor="middle">Protein</text>
<text x="4" y="182" class="ts">Intracellulært (vann)</text><text x="250" y="90" class="ts">hydrofobe haler</text><text x="250" y="16" class="ts">hydrofile hoder</text>
</svg>""",
"osmose": """<svg viewBox="0 0 400 170" role="img" aria-label="Celle i hypoton, isoton og hyperton væske">
<circle cx="66" cy="70" r="52" class="b"/><path d="M66 6 v12 M6 70 h12 M126 70 h-12" class="lb" marker-end="url(#ah)"/>
<circle cx="200" cy="70" r="40" class="b"/>
<circle cx="334" cy="70" r="28" class="b"/><path d="M334 40 v-26 M304 70 h-26 M364 70 h26" class="lb" marker-end="url(#ah)"/>
<text x="66" y="146" class="th" text-anchor="middle">Hypoton</text><text x="66" y="164" class="ts" text-anchor="middle">vann inn, sveller</text>
<text x="200" y="146" class="th" text-anchor="middle">Isoton</text><text x="200" y="164" class="ts" text-anchor="middle">ingen endring</text>
<text x="334" y="146" class="th" text-anchor="middle">Hyperton</text><text x="334" y="164" class="ts" text-anchor="middle">vann ut, skrumper</text>
</svg>""",
"proteinsyntese": """<svg viewBox="0 0 400 200" role="img" aria-label="Transkripsjon i kjernen og translasjon på ribosomet">
<rect x="4" y="4" width="160" height="150" rx="40" class="b"/><text x="84" y="30" class="th" text-anchor="middle">Kjerne</text>
<rect x="24" y="50" width="120" height="22" rx="4" class="bx"/><text x="84" y="66" class="ts" text-anchor="middle">DNA (gen)</text>
<line x1="84" y1="72" x2="84" y2="100" class="ln" marker-end="url(#ah)"/><text x="92" y="92" class="ts">transkripsjon</text>
<rect x="34" y="102" width="100" height="22" rx="4" class="y"/><text x="84" y="118" class="ts" text-anchor="middle">mRNA</text>
<path d="M134 113 H220" class="ln" marker-end="url(#ah)"/>
<ellipse cx="270" cy="113" rx="46" ry="30" class="r"/><text x="270" y="118" class="th" text-anchor="middle">Ribosom</text>
<text x="270" y="64" class="ts" text-anchor="middle">translasjon</text>
<g transform="translate(250 160)"><circle cx="0" cy="10" r="9" class="g"/><circle cx="20" cy="10" r="9" class="g"/><circle cx="40" cy="10" r="9" class="g"/><circle cx="60" cy="10" r="9" class="g"/></g>
<text x="210" y="196" class="ts">aminosyrekjede → protein</text>
</svg>""",
"tilbakekobling": """<svg viewBox="0 0 400 220" role="img" aria-label="Negativ tilbakekobling med reseptor, kontrollsenter og effektor">
<rect x="130" y="4" width="140" height="50" rx="10" class="b"/><text x="200" y="26" class="th" text-anchor="middle">Kontrollsenter</text><text x="200" y="44" class="ts" text-anchor="middle">settpunkt</text>
<rect x="4" y="90" width="130" height="50" rx="10" class="y"/><text x="69" y="112" class="th" text-anchor="middle">Reseptor</text><text x="69" y="130" class="ts" text-anchor="middle">registrerer</text>
<rect x="266" y="90" width="130" height="50" rx="10" class="g"/><text x="331" y="112" class="th" text-anchor="middle">Effektor</text><text x="331" y="130" class="ts" text-anchor="middle">retter opp</text>
<rect x="130" y="166" width="140" height="50" rx="10" class="r"/><text x="200" y="188" class="th" text-anchor="middle">Endring</text><text x="200" y="206" class="ts" text-anchor="middle">f.eks. blodtrykk faller</text>
<path d="M130 190 H69 V142" class="ln" marker-end="url(#ah)"/><path d="M69 90 V30 H128" class="ln" marker-end="url(#ah)"/><path d="M272 30 H331 V88" class="ln" marker-end="url(#ah)"/><path d="M331 140 V190 H272" class="lr" marker-end="url(#ah)"/>
<text x="326" y="158" class="tr" text-anchor="end">motvirker</text>
</svg>""",
}
