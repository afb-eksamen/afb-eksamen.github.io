FIGS = {
"skjelett": """<svg viewBox="0 0 400 360" role="img" aria-label="Forenklet skjelett forfra med latinske navn">
<g class="ln" stroke-width="5" fill="none" stroke-linecap="round">
<path d="M200 62 V200"/>
<path d="M150 82 H250"/>
<path d="M160 95 Q200 85 240 95 M158 110 Q200 100 242 110 M160 125 Q200 115 240 125 M164 140 Q200 130 236 140"/>
<path d="M150 82 L135 160 M250 82 L265 160"/>
<path d="M135 160 L120 230 M141 162 L130 232 M265 160 L280 230 M259 162 L270 232"/>
<path d="M200 140 V170"/>
<path d="M170 200 L180 280 L178 340 M230 200 L220 280 L222 340 M186 285 L186 340 M214 285 L214 340"/>
</g>
<circle cx="200" cy="35" r="26" class="bx"/>
<path d="M165 195 Q200 180 235 195 L228 220 Q200 230 172 220z" class="y"/>
<circle cx="181" cy="282" r="6" class="r"/>
<text x="232" y="30" class="ts">cranium</text>
<text x="255" y="78" class="ts">clavicula</text><text x="194" y="74" class="ts" text-anchor="end">sternum</text>
<text x="290" y="120" class="ts">costae</text><path d="M288 116 L240 112" class="ln"/>
<text x="272" y="150" class="th">humerus</text>
<text x="288" y="212" class="ts">radius / ulna</text>
<text x="40" y="250" class="ts">karpaler</text><path d="M88 246 L120 238" class="ln"/>
<text x="20" y="190" class="ts">os coxae</text><path d="M72 186 L166 205" class="ln"/>
<text x="248" y="212" class="ts"></text>
<text x="240" y="250" class="th">femur</text>
<text x="110" y="286" class="ts">patella</text><path d="M150 282 L174 282" class="ln"/>
<text x="240" y="315" class="ts">tibia (inne) /</text><text x="240" y="330" class="ts">fibula (ute)</text>
<text x="20" y="150" class="ts">scapula (bak)</text>
<text x="210" y="160" class="ts">lumbalvirvler</text>
</svg>""",
"rorknokkel": """<svg viewBox="0 0 400 300" role="img" aria-label="Rørknokkel i lengdesnitt">
<path d="M140 20 Q200 0 260 20 Q275 60 240 80 L240 220 Q275 240 260 280 Q200 300 140 280 Q125 240 160 220 L160 80 Q125 60 140 20z" class="r"/>
<path d="M150 28 Q200 12 250 28 Q258 58 232 72 L168 72 Q142 58 150 28z" class="y"/>
<path d="M150 272 Q200 288 250 272 Q258 242 232 228 L168 228 Q142 242 150 272z" class="y"/>
<line x1="162" y1="76" x2="238" y2="76" class="lb" stroke-width="3"/>
<rect x="172" y="84" width="56" height="136" class="y" opacity="0.6"/>
<path d="M140 20 Q200 0 260 20" class="lb" stroke-width="4" fill="none"/>
<text x="275" y="22" class="tb">leddbrusk</text>
<text x="275" y="50" class="th">epifyse</text><text x="275" y="64" class="ts">spongiøst, rød marg</text>
<text x="275" y="84" class="tb">epifyseskive</text><text x="275" y="98" class="ts">lengdevekst</text>
<text x="275" y="150" class="th">diafyse</text><text x="275" y="164" class="ts">kompakt bein</text>
<text x="20" y="150" class="th">marghule</text><text x="20" y="164" class="ts">gul marg (fett)</text><path d="M84 150 L180 150" class="ln"/>
<text x="20" y="230" class="tr">periost</text><text x="20" y="244" class="ts">smerte, tykkelsesvekst</text><path d="M70 226 L158 200" class="ln"/>
</svg>""",
"remodellering": """<svg viewBox="0 0 400 200" role="img" aria-label="Osteoblaster bygger og osteoklaster bryter ned bein">
<rect x="20" y="110" width="360" height="60" class="y"/>
<path d="M80 110 Q110 140 140 110" class="bx"/>
<ellipse cx="110" cy="98" rx="30" ry="14" class="r"/><text x="110" y="70" class="tr" text-anchor="middle">osteoklast</text><text x="110" y="84" class="ts" text-anchor="middle">bryter ned</text>
<circle cx="250" cy="102" r="8" class="g"/><circle cx="270" cy="102" r="8" class="g"/><circle cx="290" cy="102" r="8" class="g"/>
<text x="270" y="70" class="th" text-anchor="middle">osteoblaster</text><text x="270" y="84" class="ts" text-anchor="middle">bygger</text>
<circle cx="200" cy="145" r="6" class="b"/><text x="200" y="190" class="ts" text-anchor="middle">osteocytt inne i beinet vedlikeholder</text><path d="M200 152 V178" class="ln"/>
<text x="380" y="20" class="ts" text-anchor="end">belastning → sterkere · inaktivitet → svakere</text>
</svg>""",
"synovialledd": """<svg viewBox="0 0 400 260" role="img" aria-label="Synovialledd">
<path d="M150 10 H250 V90 Q250 110 200 112 Q150 110 150 90z" class="y"/>
<path d="M150 250 H250 V160 Q250 140 200 138 Q150 140 150 160z" class="y"/>
<path d="M152 92 Q200 118 248 92" class="lb" stroke-width="5" fill="none"/>
<path d="M152 158 Q200 132 248 158" class="lb" stroke-width="5" fill="none"/>
<path d="M135 70 Q115 125 135 180 M265 70 Q285 125 265 180" class="ln" stroke-width="4" fill="none"/>
<path d="M142 74 Q125 125 142 176 M258 74 Q275 125 258 176" class="lr" fill="none"/>
<text x="20" y="40" class="ts">knokkel</text>
<text x="290" y="96" class="tb">leddbrusk</text>
<text x="200" y="128" class="ts" text-anchor="middle">leddhule + væske</text>
<text x="290" y="130" class="th">leddkapsel</text><text x="290" y="146" class="ts">(+ leddbånd)</text>
<text x="10" y="130" class="tr">synovialhinne</text><text x="10" y="146" class="ts">lager leddvæske</text>
</svg>""",
"virvel": """<svg viewBox="0 0 400 260" role="img" aria-label="Ryggvirvel sett ovenfra med mellomvirvelskive">
<ellipse cx="200" cy="80" rx="80" ry="55" class="b"/><ellipse cx="200" cy="80" rx="40" ry="26" class="y"/>
<text x="200" y="84" class="ts" text-anchor="middle">nucleus pulposus</text>
<text x="395" y="30" class="tb" text-anchor="end">anulus fibrosus</text><path d="M320 36 L262 60" class="ln"/>
<path d="M150 135 Q200 125 250 135 L265 160 L330 165 L330 180 L262 182 L240 200 L215 250 L185 250 L160 200 L138 182 L70 180 L70 165 L135 160z" class="r"/>
<ellipse cx="200" cy="170" rx="25" ry="18" class="bx"/>
<text x="200" y="174" class="ts" text-anchor="middle">virvelhull</text>
<text x="10" y="210" class="ts">tverrtagg</text><path d="M60 206 L80 178" class="ln"/>
<text x="230" y="245" class="th">ryggtagg</text>
<text x="20" y="120" class="th">virvellegeme</text><path d="M110 116 L150 128" class="ln"/>
<text x="20" y="20" class="ts">foran ↑</text>
</svg>""",
"kne": """<svg viewBox="0 0 400 290" role="img" aria-label="Kneleddet forfra">
<path d="M150 10 H250 V100 Q260 130 240 140 H160 Q140 130 150 100z" class="y"/>
<path d="M140 165 H260 V180 Q250 190 240 190 V280 H170 V190 Q150 190 140 180z" class="y"/>
<rect x="268" y="190" width="18" height="90" class="y"/>
<path d="M150 150 Q170 140 192 150 M208 150 Q230 140 250 150" class="lb" stroke-width="7" fill="none"/>
<path d="M180 138 L220 168 M220 138 L180 168" class="lr" stroke-width="4"/>
<path d="M146 90 V185" class="ln" stroke-width="5"/><path d="M254 90 L276 200" class="ln" stroke-width="5"/>
<text x="200" y="60" class="th" text-anchor="middle">femur</text><text x="200" y="240" class="th" text-anchor="middle">tibia</text>
<text x="292" y="240" class="ts">fibula</text>
<text x="20" y="150" class="tb">menisker</text><path d="M78 146 L150 150" class="ln"/>
<text x="300" y="140" class="tr">korsbånd</text><path d="M298 138 L220 150" class="ln"/>
<text x="20" y="100" class="ts">sidebånd</text><path d="M72 96 L144 110" class="ln"/>
<text x="20" y="20" class="ts">sett forfra (patella fjernet)</text>
</svg>""",
}
