---
bron: https://github.com/op7418/guizang-game-skill
datum: 2026-12-02
thema: AI-agents die games bouwen
soort: skill
licentie: AGPL-3.0 voor de skill-documenten en scripts; de inhoud van de demogame (kunst, modellen, stemmen, muziek, tekst) is alle rechten voorbehouden (README)
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
Een skill voor Claude Code en Codex van het Chinese account 歸藏 (op7418) die een speelbare 3D-actiegame in de browser opbouwt in één HTML-bestand met three.js, inclusief door AI gemaakte assets. De README is in het Chinees (er is een `README.en.md`). Repo van 11 november 2026, 546 sterren, sindsdien niet meer bijgewerkt. Er hoort een speelbare demo bij, "雾锁山门" (Mist-Locked Gate), met vijf geriggde figuren, een eindbaasgevecht en stemmen.

## Waarom waardevol voor EL CARTEL
- De werkwijze rond zelfcontrole is concreet: vroeg testhaken inbouwen (beeld voor beeld stappen, URL-parameters om naar een niveau te springen, een F3-diagnosepaneel), screenshots nemen, en in het verslag onderscheiden wat de agent echt bekeek en wat alleen zonder fout draaide. Dat is dezelfde gedachte als "klaar is bewijs, geen melding".
- Eerlijke cijfers van de auteur: ongeveer 450 miljoen tokens inclusief testen, zeven speelrondes met vijf tot tien feedbackpunten per ronde, en het gezegde dat de skill maar op één project volledig getest is en geen kwaliteit garandeert.
- Over assets: tekst-naar-3D bleek slecht, beeld-naar-3D met eerst conceptkunst veel beter (Tripo). Dat sluit aan bij de Tripo-regel die Nathan al heeft.
- Er is een mapje met opgeschreven valkuilen (`pitfalls`) en pakketscripts (drie bouwvarianten: online, één offline HTML, mini-programma-container) die als leeslijst voor valkuilen nuttig kunnen zijn.

## Hoe te gebruiken
Als leesmateriaal en meetlat, niet installeren en niet kopiëren. AGPL-3.0 op de skilltekst is bindend als je er een afgeleide van maakt en aanbiedt, en de README zegt niet of games die ermee gebouwd zijn onder de AGPL vallen. De demo-inhoud mag je niet hergebruiken. Het is een gevechtsgame met zwaard en vechtanimaties; voor vliegen boven een archipel pakt alleen het werkpatroon over. Geen "namaken". De skill gebruikt diensten (Jimeng, Suno, Tripo) waarvoor accounts of betaling nodig zijn: geldpoort, niet zelf starten.

## Links
- Repo: https://github.com/op7418/guizang-game-skill
- Speelbare demo: https://op7418.github.io/guizang-game-skill/
- Engelse README: https://github.com/op7418/guizang-game-skill/blob/main/README.en.md

## Onzeker
- Ik las alleen de README, niet `SKILL.md` of de referenties; wat de skill precies voorschrijft per stap weet ik niet.
- Er is geen formele meetlat of scorekaart: de kwaliteit wordt door menselijke speelrondes beoordeeld, niet gemeten. De zoeker had een secundaire samenvatting; de README bevestigt de screenshot-controle, maar niet de kwaliteit van het resultaat.
- De demo heb ik niet gespeeld, dus ik kan niets zeggen over hoe goed het resultaat eruitziet.
- Eén enkel project als bewijs en maar één commitdag: het is jong en kan nog veranderen of verdwijnen.
- Of AGPL-3.0 voor ons een blokkade is (bijvoorbeeld bij overname van scripts) is niet juridisch uitgezocht.
