# Fremdrift (for meg selv)
- Artefakt slug: d407f433-c8a3-4ab7-be49-bf4a9da4b159, siste versjon: 1796141843-4ba8 (oppdater ved publisering)
- Publiser med publish_files mode patch: index.html, data.json, figs.json fra site/
- Bygg: python3 build.py ; figurer: figs/chNN.py (FIGS dict, viewBox 0 0 400 H, klasser bx r b y g t ts th tr tb ln lr lb fr fb fm, url(#ah) pil)
- Sjekk figurer: python3 shotfig.py id1 id2 → figs.png
- Datafiler: data/NN-MM.json med title, flash[{q,a}], deep[{title,fig?,body,figNote?}], quiz[{q,options,correct,expl,src}], match[{q,src,pairs}], tf[{q,src,items[[t,bool]]}], fill[{src,text med [riktig|feil|feil]}], open[{q,a,src}]
- Ferdige kapitler: 1-9,13. Gjenstår: 10,11,12,14-22
- Kap 11 ferdig, publisert 1796141843-4ba8 (siste base_version)
- Kap 12,14,15 ferdig, publisert 1796142262-d56d (siste base_version). Neste: kap 16 (9 sider)
- Kap 16-19 ferdig, publisert 1796142641-8f32 (siste base_version). Neste: kap 20 (5 sider), 21 (3), 22 (6)
- Alle 22 kap publisert 1796142964-88dd. Neste: 28 manglende figurer
- FERDIG: alle kap + 138 figurer, publisert 1796143147-b00e
- Eksamensside (grupperer etter src), header med bakgrunnsbilde, bredde 1400. Publisert 1796143629-e064
## FULLSTENDIGHETSRUNDE (bruker vil ha ALT fra Notion)
Metode: for hver side: fetch, legg til deep-kort for hver Notion-seksjon som mangler (tabeller/callouts nesten ordrett), og alle eksamensoppgaver som egne items (en per eksamen, src med oppg.nr). Kap 1 ferdig.
Ferdige kap i runden: 1 2
- NY RETNING: siden har kun Eksamen + Flashcards (deep/figurer fjernet fra publisert data; build.py + strip deep). Publisert 1796144610-fe05
- 20.12: norske figurer (øyet, fordøyelse) i deep-kort via FIG i index.html; nummererte fordøyelsesfigurer (fordoyelse_4/5/9/18, tykktarm_8) i site/img. Artefakt 1797774757-b89d
- 20.12: nummererte ørefigurer (oret_6, oret_6b, oret_4, oret_4b) i kap 7 Hørsel. Artefakt 1797776649-1aac
- 20.12: nummererte skjelettfigurer (skjelett_20, _10, _6) i kap 20-01. Apr. 2026 mangler streker for halsvirvel og korsbein. Artefakt 1797777981-2778
- 20.12: nummerert nefronfigur (nefron_8) i kap 14-02/14-04 og Nefronet i quizbilde. Artefakt 1797778643-bf0f
