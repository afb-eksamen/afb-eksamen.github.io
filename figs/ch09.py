import math
def sat(p):
    return 100 * p**2.7 / (p**2.7 + 3.6**2.7)
pts = " ".join(f"{50+ x*22:.1f},{200 - sat(x)*1.7:.1f}" for x in [i/10 for i in range(1, 151)])
FIGS = {
"metningskurve": f"""<svg viewBox="0 0 400 250" role="img" aria-label="S-formet oksygenmetningskurve">
<line x1="50" y1="200" x2="390" y2="200" class="ln" marker-end="url(#ah)"/><line x1="50" y1="200" x2="50" y2="20" class="ln" marker-end="url(#ah)"/>
<text x="220" y="236" class="ts" text-anchor="middle">pO₂ (kPa)</text><text x="56" y="22" class="ts">metning %</text>
<text x="44" y="34" class="ts" text-anchor="end">100</text><text x="44" y="119" class="ts" text-anchor="end">50</text>
{''.join(f'<text x="{50+k*22}" y="216" class="ts" text-anchor="middle">{k}</text>' for k in (2,5,8,13))}
<polyline points="{pts}" class="lr"/>
<line x1="{50+13*22}" y1="200" x2="{50+13*22}" y2="{200-sat(13)*1.7:.0f}" class="ln" stroke-dasharray="3 3"/><text x="{50+13*22}" y="{200-sat(13)*1.7-8:.0f}" class="ts" text-anchor="middle">lunger ~97 %</text>
<line x1="{50+5*22}" y1="200" x2="{50+5*22}" y2="{200-sat(5)*1.7:.0f}" class="ln" stroke-dasharray="3 3"/><text x="{50+5*22+6}" y="{200-sat(5)*1.7+20:.0f}" class="ts">vev ~70 %</text>
<text x="190" y="150" class="tb">bratt: O₂ slippes</text><text x="250" y="70" class="tb">flat: sikkerhetsmargin</text>
</svg>""",
"gassutveksling": """<svg viewBox="0 0 400 220" role="img" aria-label="Gassutveksling mellom alveole og kapillær">
<circle cx="110" cy="110" r="90" class="b"/><text x="110" y="70" class="th" text-anchor="middle">Alveole</text><text x="110" y="92" class="ts" text-anchor="middle">høy pO₂, lav pCO₂</text>
<rect x="230" y="20" width="60" height="180" rx="30" class="r"/><text x="260" y="14" class="th" text-anchor="middle">Kapillær</text>
<text x="330" y="100" class="ts">lav pO₂</text><text x="330" y="118" class="ts">høy pCO₂</text>
<path d="M150 130 H226" class="lb" marker-end="url(#ah)"/><text x="160" y="124" class="tb">O₂</text>
<path d="M226 160 H150" class="lr" marker-end="url(#ah)"/><text x="190" y="178" class="tr">CO₂</text>
<text x="10" y="214" class="ts">Barriere: enlaget plateepitel + basalmembran + endotel</text>
</svg>""",
"lungevolum": """<svg viewBox="0 0 400 230" role="img" aria-label="Lungevolumer fra spirometri">
<rect x="250" y="20" width="40" height="180" class="bx"/><rect x="250" y="160" width="40" height="40" class="g"/>
<rect x="300" y="20" width="40" height="140" class="b"/>
<path d="M20 120 q15 -25 30 0 q15 25 30 0 q15 -25 30 0 L130 120 Q140 20 150 20 Q160 20 170 160 Q180 160 190 120 q15 -25 30 0" class="lr"/>
<line x1="20" y1="96" x2="240" y2="96" class="ln" stroke-dasharray="3 3"/><line x1="20" y1="144" x2="240" y2="144" class="ln" stroke-dasharray="3 3"/>
<text x="20" y="216" class="ts">tidevolum ≈ 0,5 L mellom de stiplede linjene</text>
<text x="270" y="190" class="ts" text-anchor="middle">RV</text><text x="320" y="96" class="tb" text-anchor="middle">VK</text><text x="350" y="100" class="ts">4–5 L</text>
<text x="160" y="16" class="ts">maks inn</text><text x="160" y="176" class="ts">maks ut</text>
</svg>""",
"luftveier": """<svg viewBox="0 0 400 260" role="img" aria-label="Luftveiene fra nese til alveoler">
<path d="M80 20 Q 120 10 140 40 L140 80" class="ln" stroke-width="10" stroke-linecap="round" opacity=".4"/>
<rect x="133" y="80" width="14" height="70" rx="4" class="y"/>
<path d="M140 150 L100 190 M140 150 L180 190" class="lb" stroke-width="6" stroke-linecap="round"/>
<path d="M100 190 L80 220 M100 190 L112 224 M180 190 L170 222 M180 190 L200 220" class="lb" stroke-width="3"/>
<g class="r">""" + "".join(f'<circle cx="{x}" cy="{y}" r="6"/>' for x, y in [(78,228),(112,232),(170,230),(202,228)]) + """</g>
<text x="230" y="30" class="ts">nesehule (øvre)</text><text x="230" y="60" class="ts">svelg, strupehode</text>
<text x="230" y="110" class="th">luftrør</text><text x="230" y="128" class="ts">bruskringer</text>
<text x="230" y="168" class="th">bronkier → bronkioler</text><text x="230" y="230" class="tr">alveoler</text>
</svg>""",
"ventilasjon": """<svg viewBox="0 0 400 220" role="img" aria-label="Inspirasjon og ekspirasjon">
<g><path d="M30 40 Q100 10 170 40 V170 H30z" class="b"/><path d="M30 170 Q100 200 170 170" class="lr" stroke-width="4"/>
<text x="100" y="100" class="th" text-anchor="middle">Inspirasjon</text><text x="100" y="120" class="ts" text-anchor="middle">aktiv, volum ↑</text><text x="100" y="138" class="ts" text-anchor="middle">trykk ↓, luft inn</text>
<path d="M100 186 v20" class="lr" marker-end="url(#ah)"/><text x="40" y="212" class="tr">diafragma ned</text></g>
<g transform="translate(200 0)"><path d="M30 60 Q100 40 170 60 V150 H30z" class="bx"/><path d="M30 150 Q100 110 170 150" class="ln" stroke-width="4"/>
<text x="100" y="90" class="th" text-anchor="middle">Ekspirasjon</text><text x="100" y="110" class="ts" text-anchor="middle">passiv i hvile</text>
<text x="100" y="180" class="ts" text-anchor="middle">elastisitet, luft ut</text></g>
</svg>""",
}
