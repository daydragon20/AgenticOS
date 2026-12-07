---
bron: https://github.com/elemarin/renderoni
datum: 2026-12-07
thema: 6 Agents en keuren (determinisme en headless testen)
soort: engine/framework (three.js + Rapier, TypeScript)
licentie: MIT (LICENSE-bestand aanwezig, Esteban Leandro Marín, 2026)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een kleine open-source spelengine die three.js en Rapier (WASM) aan een vaste 60 Hz-tick koppelt, met een headless modus (Node, Vitest) en een MCP-server zodat een agent het spel kan beschrijven, bedienen, tikken laten doorlopen en controleren. 4 sterren, gemaakt in augustus 2026, laatste code-push 10-10-2026, geen archief. De repo bevat ook een eigen vliegdemo (AlpenDrop: vliegtuig en drone met windzones) en een demo-site op GitHub Pages.

## Waarom waardevol voor EL CARTEL
- Het determinisme-contract is eerlijk en meetbaar opgeschreven: de toestand van alle entiteiten (positie, rotatie, snelheden, naar gehele getallen gerond op 1/4096) wordt met xxHash gehasht. Een vaste hash mag alleen op één gepinde combinatie (Node 22, Linux, x64); op andere platforms (browsers, Windows) controleer je uitkomsten (posities, contacten, winst/verlies) in plaats van de hash. Dat is precies het soort poort dat een agent-bouwlijn nodig heeft om "dezelfde invoer geeft dezelfde vlucht" te bewijzen zonder te doen alsof floats overal gelijk zijn.
- De poort zelf is bruikbaar als meetlat: `src/core/hashing.ts`, `tests/gates/determinism_hash_gate.test.ts` en `scripts/report-determinism-platform.mjs` laten zien hoe je een hash-versienummer meemengt (een verouderde vaste waarde faalt hard), NaN en Infinity weigert, en entiteiten in volgorde-onafhankelijke vorm hasht.
- Acht poortbestanden in `tests/gates/` (o.a. levenscyclus-lek, MCP-contract, release-contract) tonen een werkwijze om een spel in CI te keuren; sluit aan bij [[2026-12-06 Fix Your Timestep vaste stap en interpolatie]].
- Het vliegvoorbeeld (`src/demo/games/alpendrop/flight/`: vliegtuigbesturing van 200 regels, windsysteem van 360 regels met crosswind-, thermiek- en shearzones) is een kleine, werkende referentie voor wind als zone-systeem naast onze eigen vliegfysica.

## Hoe te gebruiken
- MIT: code lezen en hergebruiken mag, met copyrightvermelding. Wij gebruiken het als meetlat voor onze eigen determinisme-poort en replay-keuring, niet als engine en niet namaken: EL CARTEL heeft eigen fysica en eigen vliegmodel.
- Alleen de aanpak overnemen: gehele-getalquantisatie van de toestand, hash met versienummer, aparte contracten per platform.
- De MCP-tools (`describe`, `observe`, `act`, `step`, `check`) zijn een voorbeeld van een compacte waarneming (README: minder dan 500 bytes) voor agents.

## Links
- Repo: https://github.com/elemarin/renderoni
- Demo: https://elemarin.github.io/renderoni/
- Determinisme-poort: `src/core/hashing.ts`, `scripts/report-determinism-platform.mjs`, `tests/gates/determinism_hash_gate.test.ts`
- Vliegdemo: `src/demo/games/alpendrop/flight/`

## Onzeker
- Het replay-bestand (`src/replays/index.ts`, 92 regels: opgenomen acties plus keyframes met hash) bestaat, maar wordt nergens in de engine aangeroepen en de CHANGELOG zegt dat `renderoni/replays` geen publieke API is. De kandidaatbeschrijving "replay-bundel met hashes" is dus overdreven: het is een los begin, geen werkend systeem. Niet zelf uitgevoerd.
- De vaste hash geldt alleen op Linux x64 met Node 22; of Rapier-WASM in de browser bit-voor-bit hetzelfde doet op verschillende pc's en gpu's is hier niet bewezen. De README noemt "Production" voor determinisme, maar de eigen code zegt dat de bytelay-out voor 1.0 kon veranderen.
- Eén maker, 5 open meldingen, historie in de kloon is ondiep; de repo is jong. Eén commit in de ondiepe kloon betekent niets over de echte historie.
- Framesnelheid wordt niet gemeten ("60 FPS is het target", staat in het bundelbudget). Er zijn dus geen prestatiecijfers.
- Het vliegmodel is een arcade-glider ("flappy-glider"), geen realistisch vliegmodel; alleen de windzones zijn interessant.
