C = lambda x, y, r, cls, t: f'<circle cx="{x}" cy="{y}" r="{r}" class="{cls}"/><text x="{x}" y="{y+5}" class="th" text-anchor="middle">{t}</text>'
FIGS = {
"mitose-meiose": f"""<svg viewBox="0 0 400 240" role="img" aria-label="Mitose gir to like celler med 46, meiose gir fire ulike med 23">
<text x="100" y="18" class="th" text-anchor="middle">Mitose</text><text x="300" y="18" class="th" text-anchor="middle">Meiose</text>
{C(100,60,26,'b','46')}<path d="M88 86 L60 128 M112 86 L140 128" class="ln" marker-end="url(#ah)"/>{C(56,150,22,'b','46')}{C(144,150,22,'b','46')}
<text x="100" y="200" class="ts" text-anchor="middle">2 like, diploide</text><text x="100" y="218" class="ts" text-anchor="middle">vekst og reparasjon</text>
{C(300,60,26,'r','46')}<path d="M288 86 L248 128 M312 86 L352 128" class="ln" marker-end="url(#ah)"/>
{C(230,150,16,'y','23')}{C(268,150,16,'y','23')}{C(332,150,16,'y','23')}{C(370,150,16,'y','23')}
<text x="300" y="200" class="ts" text-anchor="middle">4 ulike, haploide</text><text x="300" y="218" class="ts" text-anchor="middle">bare i testikler og eggstokker</text>
</svg>""",
"zygote": f"""<svg viewBox="0 0 400 150" role="img" aria-label="Sædcelle med 23 og eggcelle med 23 blir zygote med 46">
{C(50,70,24,'b','23')}<text x="50" y="120" class="ts" text-anchor="middle">sædcelle</text>
<text x="104" y="76" class="th" text-anchor="middle">+</text>
{C(160,70,32,'r','23')}<text x="160" y="124" class="ts" text-anchor="middle">eggcelle</text>
<line x1="200" y1="70" x2="250" y2="70" class="ln" marker-end="url(#ah)"/>
{C(310,70,40,'y','46')}<text x="310" y="132" class="th" text-anchor="middle">zygote (diploid)</text>
</svg>""",
"krysning": """<svg viewBox="0 0 400 230" role="img" aria-label="Krysningsskjema Aa ganger Aa">
<text x="190" y="22" class="ts" text-anchor="middle">mor</text><text x="20" y="130" class="ts">far</text>
<text x="150" y="50" class="th" text-anchor="middle">A</text><text x="250" y="50" class="th" text-anchor="middle">a</text>
<text x="80" y="110" class="th" text-anchor="middle">A</text><text x="80" y="190" class="th" text-anchor="middle">a</text>
<rect x="100" y="64" width="100" height="76" class="g"/><text x="150" y="100" class="th" text-anchor="middle">AA</text><text x="150" y="120" class="ts" text-anchor="middle">frisk</text>
<rect x="200" y="64" width="100" height="76" class="y"/><text x="250" y="100" class="th" text-anchor="middle">Aa</text><text x="250" y="120" class="ts" text-anchor="middle">bærer</text>
<rect x="100" y="140" width="100" height="76" class="y"/><text x="150" y="176" class="th" text-anchor="middle">Aa</text><text x="150" y="196" class="ts" text-anchor="middle">bærer</text>
<rect x="200" y="140" width="100" height="76" class="r"/><text x="250" y="176" class="th" text-anchor="middle">aa</text><text x="250" y="196" class="ts" text-anchor="middle">syk</text>
<text x="314" y="100" class="ts">25 % frisk</text><text x="314" y="140" class="ts">50 % bærer</text><text x="314" y="180" class="tr">25 % syk</text>
</svg>""",
"epitel": """<svg viewBox="0 0 400 230" role="img" aria-label="Enlaget plateepitel, flerlaget plateepitel og sylinderepitel">
<g>""" + "".join(f'<rect x="{10+i*30}" y="40" width="30" height="10" rx="3" class="b"/>' for i in range(4)) + """</g>
<text x="10" y="24" class="th">Enlaget plateepitel</text><text x="10" y="72" class="ts">tynt: diffusjon</text>
<g>""" + "".join(f'<rect x="{210+i*30}" y="{20+j*12}" width="30" height="12" rx="3" class="{"y" if j<2 else "b"}"/>' for i in range(6) for j in range(5)) + """</g>
<text x="210" y="100" class="th">Flerlaget plateepitel</text><text x="210" y="118" class="ts">huden: stor styrke</text>
<g>""" + "".join(f'<rect x="{10+i*30}" y="160" width="30" height="50" rx="4" class="r"/><path d="M{14+i*30} 160 v-10 M{20+i*30} 160 v-10 M{26+i*30} 160 v-10 M{32+i*30} 160 v-10" class="lr" stroke-width="1"/>' for i in range(6)) + """</g>
<text x="210" y="160" class="th">Sylinderepitel</text><text x="210" y="178" class="ts">høye celler med mikrovilli</text><text x="210" y="196" class="ts">eller cilier: absorpsjon</text><text x="210" y="214" class="ts">og sekresjon</text>
</svg>""",
"muskeltyper": """<svg viewBox="0 0 400 220" role="img" aria-label="Glatt, skjelett- og hjertemuskelvev">
<g>""" + "".join(f'<path d="M{20+i*12} {30+(i%2)*6} q 30 -14 60 0 q -30 14 -60 0" class="r"/>' for i in range(5)) + """</g>
<text x="20" y="100" class="th">Glatt</text><text x="20" y="118" class="ts">ikke stripet</text><text x="20" y="136" class="ts">autonomt</text>
<rect x="150" y="20" width="100" height="50" rx="8" class="r"/>""" + "".join(f'<line x1="{156+i*8}" y1="22" x2="{156+i*8}" y2="68" class="lr" stroke-width="1"/>' for i in range(12)) + """<circle cx="170" cy="45" r="3" class="fb"/><circle cx="210" cy="40" r="3" class="fb"/><circle cx="236" cy="50" r="3" class="fb"/>
<text x="150" y="100" class="th">Skjelett</text><text x="150" y="118" class="ts">tverrstripet</text><text x="150" y="136" class="ts">viljestyrt</text><text x="150" y="154" class="ts">mange kjerner</text>
<path d="M290 20 h40 l10 20 h40 v30 h-50 l-10 -20 h-30z" class="r"/>""" + "".join(f'<line x1="{296+i*8}" y1="24" x2="{296+i*8}" y2="44" class="lr" stroke-width="1"/>' for i in range(5)) + """
<text x="290" y="100" class="th">Hjerte</text><text x="290" y="118" class="ts">tverrstripet</text><text x="290" y="136" class="ts">autonomt</text><text x="290" y="154" class="ts">egen pacemaker</text>
<text x="20" y="190" class="ts">Tverrstriper = ordnede aktin- og myosintråder.</text>
</svg>""",
"nevron": """<svg viewBox="0 0 400 180" role="img" aria-label="Nervecelle med dendritter, cellekropp, akson og myelin">
<circle cx="70" cy="80" r="26" class="b"/><circle cx="70" cy="80" r="8" class="fb"/>
<path d="M50 62 l-30 -30 M46 82 l-36 0 M52 100 l-28 30 M70 54 l0 -36 M88 60 l20 -34" class="lb"/>
<line x1="96" y1="80" x2="370" y2="80" class="lb"/>
""" + "".join(f'<rect x="{120+i*58}" y="70" width="46" height="20" rx="10" class="y"/>' for i in range(4)) + """
<path d="M370 80 l20 -16 M370 80 l20 0 M370 80 l20 16" class="lb"/>
<text x="10" y="150" class="ts">Dendritter + cellekropp</text><text x="200" y="120" class="ts" text-anchor="middle">Akson med myelin (gliaceller)</text><text x="390" y="150" class="ts" text-anchor="end">Endeknapper</text>
<text x="250" y="40" class="tr" text-anchor="middle">impulsen går denne veien →</text>
</svg>""",
}
