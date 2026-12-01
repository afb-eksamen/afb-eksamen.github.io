P = lambda x: f'<g transform="translate({x} 0)"><circle cx="64" cy="40" r="14" class="bx"/><rect x="44" y="58" width="40" height="70" rx="12" class="bx"/><rect x="30" y="60" width="10" height="60" rx="5" class="bx"/><rect x="88" y="60" width="10" height="60" rx="5" class="bx"/><rect x="47" y="130" width="14" height="60" rx="6" class="bx"/><rect x="67" y="130" width="14" height="60" rx="6" class="bx"/></g>'
FIGS = {
"plan": f"""<svg viewBox="0 0 400 250" role="img" aria-label="Sagittalplan, frontalplan og transversalplan">
{P(0)}{P(134)}{P(268)}
<line x1="64" y1="16" x2="64" y2="200" class="lr" stroke-dasharray="5 4"/>
<rect x="166" y="16" width="64" height="186" rx="4" fill="none" class="lb" stroke-dasharray="5 4" transform="skewY(-8) translate(0 28)"/>
<line x1="280" y1="100" x2="384" y2="100" class="lr" stroke-dasharray="5 4"/>
<text x="64" y="225" class="th" text-anchor="middle">Sagittal</text><text x="64" y="243" class="ts" text-anchor="middle">høyre | venstre</text>
<text x="198" y="225" class="th" text-anchor="middle">Frontal</text><text x="198" y="243" class="ts" text-anchor="middle">foran | bak</text>
<text x="332" y="225" class="th" text-anchor="middle">Transversal</text><text x="332" y="243" class="ts" text-anchor="middle">over | under</text>
</svg>""",
"retninger": f"""<svg viewBox="0 0 400 260" role="img" aria-label="Retningsbegreper">
<g transform="translate(136 30)">{P(0)}</g>
<line x1="200" y1="20" x2="200" y2="240" class="ln" stroke-dasharray="3 4"/>
<line x1="200" y1="60" x2="200" y2="18" class="lr" marker-end="url(#ah)"/><text x="210" y="24" class="tr">Superior / kranial</text>
<line x1="200" y1="215" x2="200" y2="245" class="lr" marker-end="url(#ah)"/><text x="210" y="248" class="tr">Inferior / kaudal</text>
<line x1="186" y1="140" x2="140" y2="140" class="lb" marker-end="url(#ah)"/><text x="4" y="136" class="tb">Lateral</text><text x="4" y="154" class="ts">bort fra midtlinjen</text>
<line x1="276" y1="120" x2="214" y2="120" class="lb" marker-end="url(#ah)"/><text x="282" y="116" class="tb">Medial</text><text x="282" y="134" class="ts">mot midtlinjen</text>
<line x1="242" y1="168" x2="242" y2="146" class="ln" marker-end="url(#ah)"/><line x1="242" y1="178" x2="242" y2="216" class="ln" marker-end="url(#ah)"/>
<text x="282" y="176" class="th">Proksimal ↑</text><text x="282" y="196" class="th">Distal ↓</text><text x="282" y="214" class="ts">langs arm og bein</text>
</svg>""",
"bevegelser": """<svg viewBox="0 0 400 230" role="img" aria-label="Fleksjon, ekstensjon, abduksjon og adduksjon">
<g><line x1="30" y1="20" x2="30" y2="80" class="ln" stroke-width="7" stroke-linecap="round"/><line x1="30" y1="80" x2="80" y2="45" class="lr" stroke-width="7" stroke-linecap="round"/>
<text x="100" y="40" class="th">Fleksjon</text><text x="100" y="58" class="ts">bøying, mindre vinkel</text></g>
<g transform="translate(200 0)"><line x1="30" y1="20" x2="30" y2="80" class="ln" stroke-width="7" stroke-linecap="round"/><line x1="30" y1="80" x2="30" y2="104" class="lb" stroke-width="7" stroke-linecap="round"/>
<text x="60" y="40" class="th">Ekstensjon</text><text x="60" y="58" class="ts">strekking, større vinkel</text></g>
<g transform="translate(0 120)"><circle cx="40" cy="14" r="10" class="bx"/><rect x="30" y="28" width="20" height="60" rx="8" class="bx"/><line x1="52" y1="34" x2="88" y2="10" class="lr" stroke-width="7" stroke-linecap="round"/>
<text x="100" y="40" class="th">Abduksjon</text><text x="100" y="58" class="ts">bort fra midtlinjen</text></g>
<g transform="translate(200 120)"><circle cx="40" cy="14" r="10" class="bx"/><rect x="30" y="28" width="20" height="60" rx="8" class="bx"/><line x1="54" y1="34" x2="58" y2="86" class="lb" stroke-width="7" stroke-linecap="round"/>
<text x="76" y="40" class="th">Adduksjon</text><text x="76" y="58" class="ts">mot midtlinjen</text></g>
</svg>""",
}
