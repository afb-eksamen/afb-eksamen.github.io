# AFB eksamen og flashcards

Studieside for nasjonal deleksamen i anatomi, fysiologi og biokjemi (AFB).

- **Flashcards** – 1156 kort fra notatene, med egne bilder, egne kort og redigering (lagres på Claude-kontoen når siden kjøres som artifact, ellers i nettleseren).
- **Eksamen** – NOKUT-oppgaver gruppert per eksamen.
- **Skriv svaret** – skriv svaret med egne ord, automatisk retting.

Selve nettsiden ligger i `site/` (`index.html`, `data.json`, `quizq.js`, fonter og headerbilde).
`data/` er kildedata per kapittel; `python3 build.py` bygger `site/data.json`.
