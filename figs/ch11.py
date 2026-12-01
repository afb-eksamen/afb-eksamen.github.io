FIGS = {
"kretslop": """<svg viewBox="0 0 400 300" role="img" aria-label="Det store og det lille kretsløpet">
<rect x="130" y="10" width="140" height="40" rx="10" class="g"/><text x="200" y="35" class="th" text-anchor="middle">Lungekapillærer</text>
<rect x="100" y="120" width="90" height="60" rx="10" class="b"/><text x="145" y="146" class="th" text-anchor="middle">Høyre</text><text x="145" y="164" class="ts" text-anchor="middle">hjertehalvdel</text>
<rect x="210" y="120" width="90" height="60" rx="10" class="r"/><text x="255" y="146" class="th" text-anchor="middle">Venstre</text><text x="255" y="164" class="ts" text-anchor="middle">hjertehalvdel</text>
<rect x="130" y="250" width="140" height="40" rx="10" class="g"/><text x="200" y="275" class="th" text-anchor="middle">Vevskapillærer</text>
<path d="M130 118 V40 H128" class="lb" marker-end="url(#ah)"/><text x="122" y="80" class="tb" text-anchor="end">lungearterier</text>
<path d="M272 30 H275 V116" class="lr" marker-end="url(#ah)"/><text x="284" y="80" class="tr">lungevener</text>
<path d="M285 182 V270 H274" class="lr" marker-end="url(#ah)"/><text x="294" y="225" class="tr">aorta → arterier</text>
<path d="M126 270 H115 V184" class="lb" marker-end="url(#ah)"/><text x="108" y="225" class="tb" text-anchor="end">vener → v. cava</text>
<text x="200" y="100" class="ts" text-anchor="middle">lille kretsløp</text>
<text x="200" y="212" class="ts" text-anchor="middle">store kretsløp</text>
</svg>""",
"blodarer": """<svg viewBox="0 0 400 210" role="img" aria-label="Tverrsnitt av arterie, arteriole, kapillær og vene">
<circle cx="55" cy="80" r="42" class="r"/><circle cx="55" cy="80" r="26" class="y"/><circle cx="55" cy="80" r="16" class="bx"/>
<text x="55" y="145" class="th" text-anchor="middle">Arterie</text><text x="55" y="162" class="ts" text-anchor="middle">tykk, elastisk</text>
<circle cx="150" cy="80" r="26" class="r"/><circle cx="150" cy="80" r="8" class="bx"/>
<text x="150" y="145" class="th" text-anchor="middle">Arteriole</text><text x="150" y="162" class="ts" text-anchor="middle">mye glatt muskel</text>
<circle cx="235" cy="80" r="10" class="g"/><circle cx="235" cy="80" r="7" class="bx"/>
<text x="235" y="145" class="th" text-anchor="middle">Kapillær</text><text x="235" y="162" class="ts" text-anchor="middle">bare endotel</text>
<ellipse cx="335" cy="80" rx="48" ry="32" class="b"/><ellipse cx="335" cy="80" rx="40" ry="24" class="bx"/>
<path d="M310 80 L335 64 M360 80 L335 64" class="lb"/>
<text x="335" y="145" class="th" text-anchor="middle">Vene</text><text x="335" y="162" class="ts" text-anchor="middle">tynn vegg, klaffer</text>
<text x="200" y="198" class="ts" text-anchor="middle">rød = glatt muskel · gul = elastisk vev</text>
</svg>""",
"arterier": """<svg viewBox="0 0 400 330" role="img" aria-label="Kart over viktige arterier">
<circle cx="200" cy="30" r="22" class="bx"/>
<path d="M200 52 V80" class="lr" stroke-width="3"/>
<path d="M188 54 V30 M212 54 V30" class="lr"/><text x="226" y="40" class="tr">a. carotis communis</text>
<path d="M200 80 Q200 70 180 80 L120 100 L100 150 L90 195" class="lr" stroke-width="3" fill="none"/>
<path d="M200 80 L280 100 L300 150 L310 195" class="lr" stroke-width="3" fill="none"/>
<text x="100" y="125" class="tr" text-anchor="end">a. brachialis</text><text x="84" y="185" class="tr" text-anchor="end">a. radialis</text>
<path d="M200 80 V200" class="lr" stroke-width="4"/><text x="210" y="140" class="th">aorta</text>
<path d="M200 200 L165 225 L160 300 L158 322" class="lr" stroke-width="3" fill="none"/>
<path d="M200 200 L235 225 L240 300 L242 322" class="lr" stroke-width="3" fill="none"/>
<text x="250" y="222" class="tr">a. iliaca communis</text>
<text x="250" y="262" class="tr">a. femoralis</text>
<text x="250" y="295" class="tr">a. poplitea (kne)</text>
<text x="150" y="318" class="tr" text-anchor="end">a. dorsalis pedis</text>
<circle cx="222" cy="168" r="5" class="r"/><text x="232" y="172" class="ts">a. renalis (nyre)</text>
</svg>""",
"arteriole": """<svg viewBox="0 0 400 200" role="img" aria-label="Vasokonstriksjon og vasodilatasjon">
<rect x="20" y="40" width="160" height="70" rx="8" class="r"/><rect x="20" y="66" width="160" height="18" class="bx"/>
<text x="100" y="30" class="th" text-anchor="middle">Vasokonstriksjon</text>
<text x="100" y="135" class="ts" text-anchor="middle">diameter ↓ → TPM ↑</text><text x="100" y="155" class="tr" text-anchor="middle">blodtrykk ↑</text><text x="100" y="175" class="ts" text-anchor="middle">mindre blod til vevet</text>
<rect x="220" y="40" width="160" height="70" rx="8" class="r"/><rect x="220" y="52" width="160" height="46" class="bx"/>
<text x="300" y="30" class="th" text-anchor="middle">Vasodilatasjon</text>
<text x="300" y="135" class="ts" text-anchor="middle">diameter ↑ → TPM ↓</text><text x="300" y="155" class="tb" text-anchor="middle">blodtrykk ↓</text><text x="300" y="175" class="ts" text-anchor="middle">mer blod til vevet</text>
</svg>""",
"baroreflex": """<svg viewBox="0 0 400 270" role="img" aria-label="Blodtrykksrefleksen ved blodtrykksfall">
<rect x="10" y="10" width="160" height="50" rx="10" class="y"/><text x="90" y="32" class="th" text-anchor="middle">Blodtrykket faller</text><text x="90" y="50" class="ts" text-anchor="middle">mindre strekk</text>
<rect x="10" y="90" width="160" height="50" rx="10" class="b"/><text x="90" y="112" class="th" text-anchor="middle">Baroreseptorer</text><text x="90" y="130" class="ts" text-anchor="middle">aortabuen, a. carotis</text>
<rect x="210" y="90" width="180" height="50" rx="10" class="bx"/><text x="300" y="112" class="th" text-anchor="middle">Sirkulasjonssenteret</text><text x="300" y="130" class="ts" text-anchor="middle">medulla oblongata</text>
<path d="M90 62 V86" class="ln" marker-end="url(#ah)"/><path d="M172 115 H206" class="ln" marker-end="url(#ah)"/>
<rect x="210" y="170" width="180" height="40" rx="10" class="r"/><text x="300" y="195" class="th" text-anchor="middle">Sympatikus ↑ · vagus ↓</text>
<path d="M300 142 V166" class="ln" marker-end="url(#ah)"/>
<text x="10" y="180" class="ts">• HF og kontraktilitet ↑ → MV ↑</text>
<text x="10" y="200" class="ts">• vasokonstriksjon → TPM ↑</text>
<text x="10" y="220" class="ts">• adrenalin fra binyremargen</text>
<text x="10" y="240" class="ts">• renin fra nyrene (RAAS)</text>
<rect x="210" y="225" width="180" height="40" rx="10" class="g"/><text x="300" y="250" class="th" text-anchor="middle">Blodtrykket stiger</text>
<path d="M300 212 V221" class="ln" marker-end="url(#ah)"/>
</svg>""",
"raas": """<svg viewBox="0 0 400 260" role="img" aria-label="Renin-angiotensin-aldosteron-systemet">
<rect x="10" y="10" width="170" height="36" rx="8" class="y"/><text x="95" y="33" class="th" text-anchor="middle">Lavt BT i nyren</text>
<rect x="220" y="10" width="170" height="36" rx="8" class="bx"/><text x="305" y="33" class="th" text-anchor="middle">Renin (nyren)</text>
<path d="M182 28 H216" class="ln" marker-end="url(#ah)"/>
<rect x="10" y="70" width="170" height="36" rx="8" class="bx"/><text x="95" y="93" class="th" text-anchor="middle">Angiotensinogen</text><text x="95" y="120" class="ts" text-anchor="middle">fra leveren</text>
<rect x="220" y="70" width="170" height="36" rx="8" class="bx"/><text x="305" y="93" class="th" text-anchor="middle">Angiotensin I</text>
<path d="M182 88 H216" class="ln" marker-end="url(#ah)"/><path d="M305 48 V66" class="ln" marker-end="url(#ah)"/>
<rect x="220" y="140" width="170" height="36" rx="8" class="r"/><text x="305" y="163" class="th" text-anchor="middle">Angiotensin II</text>
<path d="M305 108 V136" class="ln" marker-end="url(#ah)"/><text x="315" y="127" class="ts">ACE (lungene)</text>
<path d="M218 158 H140 V176" class="ln" marker-end="url(#ah)"/>
<text x="10" y="196" class="ts">• vasokonstriksjon → TPM ↑</text>
<text x="10" y="214" class="ts">• aldosteron → Na⁺ og vann holdes</text>
<text x="10" y="232" class="ts">• ADH og tørst → blodvolum ↑</text>
<rect x="230" y="205" width="160" height="36" rx="8" class="g"/><text x="310" y="228" class="th" text-anchor="middle">Blodtrykket stiger</text>
</svg>""",
"venepumpe": """<svg viewBox="0 0 400 260" role="img" aria-label="Muskelvenepumpen og veneklaffer">
<rect x="150" y="20" width="60" height="220" rx="10" class="b"/>
<path d="M150 70 L180 92 L210 70" class="lb" stroke-width="3" fill="none"/>
<path d="M150 190 L180 212 L210 190" class="lb" stroke-width="3" fill="none"/>
<path d="M155 70 L180 52 L205 70" class="ln" stroke-width="3" fill="none"/>
<ellipse cx="105" cy="140" rx="40" ry="60" class="r"/><ellipse cx="255" cy="140" rx="40" ry="60" class="r"/>
<text x="105" y="145" class="th" text-anchor="middle">muskel</text><text x="255" y="145" class="th" text-anchor="middle">muskel</text>
<path d="M147 140 H158 M213 140 H202" class="ln" stroke-width="3"/>
<path d="M180 170 V110" class="lb" stroke-width="3" marker-end="url(#ah)"/>
<text x="300" y="45" class="tb">åpen klaff</text><path d="M298 42 H215" class="lb"/>
<text x="300" y="215" class="tb">lukket klaff</text><path d="M298 212 H215" class="lb"/>
<text x="180" y="14" class="ts" text-anchor="middle">mot hjertet ↑</text>
<text x="20" y="250" class="ts">Kontraksjon klemmer venen, klaffene gir én retning</text>
</svg>""",
"kapillar": """<svg viewBox="0 0 400 220" role="img" aria-label="Væskeutveksling i kapillæren">
<rect x="30" y="80" width="340" height="50" rx="25" class="r"/>
<text x="40" y="70" class="tr">arteriell ende</text><text x="360" y="70" class="tb" text-anchor="end">venøs ende</text>
<text x="200" y="110" class="th" text-anchor="middle">kapillær (albumin blir i blodet)</text>
<path d="M90 130 V170" class="lr" marker-end="url(#ah)"/><path d="M120 130 V170" class="lr" marker-end="url(#ah)"/>
<text x="40" y="190" class="ts">hydrostatisk trykk</text><text x="40" y="206" class="ts">presser væske UT</text>
<path d="M290 170 V134" class="lb" marker-end="url(#ah)"/><path d="M320 170 V134" class="lb" marker-end="url(#ah)"/>
<text x="250" y="190" class="ts">proteinosmotisk trykk</text><text x="250" y="206" class="ts">trekker væske INN</text>
<rect x="160" y="160" width="80" height="30" rx="8" class="g"/><text x="200" y="180" class="th" text-anchor="middle">lymfe</text>
<text x="200" y="210" class="ts" text-anchor="middle">tar overskuddet</text>
</svg>""",
}
