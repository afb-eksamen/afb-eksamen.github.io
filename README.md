# AFB eksamen og flashcards

Studieside for nasjonal deleksamen i anatomi, fysiologi og biokjemi (AFB).

- **Flashcards** – 1156 kort fra notatene, med egne bilder, egne kort og redigering (lagres på Claude-kontoen når siden kjøres som artifact, ellers i nettleseren).
- **Eksamen** – NOKUT-oppgaver gruppert per eksamen.
- **Skriv svaret** – skriv svaret med egne ord, automatisk retting.

Selve nettsiden ligger i `site/` (`index.html`, `data.json`, `quizq.js`, fonter og headerbilde).
`data/` er kildedata per kapittel; `python3 build.py` bygger `site/data.json`.

## Brukere med Firebase

Siden støtter egne brukere (e-post/passord eller Google) via Firebase. Per bruker lagres kortene man kan, stjerner, egne og redigerte kort og hvor man slapp.

1. Lag et prosjekt på https://console.firebase.google.com
2. **Build → Authentication → Get started**: slå på *Email/Password* og *Google*. Under *Settings → Authorized domains*, legg til `josefinereichgjer.github.io`.
3. **Build → Firestore Database → Create database** (production mode). Lim inn reglene fra `firestore.rules` under *Rules* og publiser.
4. **Prosjektinnstillinger → Dine apper → Web (</>)**: registrer en app og kopier `firebaseConfig` inn i `site/firebase-config.js`.
