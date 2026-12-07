---
bron: https://github.com/KhronosGroup/glTF-Validator
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: tool (validator, poortcontrole)
licentie: Apache-2.0 (LICENSE-bestand aanwezig)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
De officiële validator van de Khronos Group voor glTF 2.0- en GLB-bestanden. Hij controleert de structuur tegen de specificatie, interne verwijzingen, binaire data (bijvoorbeeld NaN-waarden, ongeldige quaternions, verkeerde min/max), animaties, afbeeldingen en een lange lijst materiaalextensies, en schrijft een JSON-rapport met fouten, waarschuwingen en statistieken. Er is een commandoregeltool (exitcode niet-nul bij fouten), een npm-pakket en een webversie die volledig in de browser draait. 486 sterren, laatste push 24-11-2026.

## Waarom waardevol voor EL CARTEL
- Elke asset die een agent of pipeline maakt (Blender-export, MPFB-mens, Tripo, museumscan) kan stil kapot zijn. Een validator in de poort geeft een harde telling (ok, waarschuwing, fout) in plaats van "laadt in de browser, dus goed".
- De exitcode maakt hem geschikt als automatische poort in de assetketen en in CI.
- Het rapport bevat statistieken (aantal driehoeken, materialen, texturen) die als budgetcontrole voor zwakke laptops kunnen dienen.

## Hoe te gebruiken
- Apache-2.0: vrij te gebruiken, ook commercieel; licentie en NOTICE meeleveren als hij mee in een product zou gaan (hier niet nodig, hij blijft een bouwtool).
- In de poort na export en na compressie met [[2026-12-03 meshoptimizer en gltfpack]]; testen met [[2026-12-03 glTF Sample Assets testmodellen]].
- Een geldig bestand is nog geen mooi bestand: de validator vervangt het beeld naast de referentie niet.

## Links
- Repo: https://github.com/KhronosGroup/glTF-Validator
- Webversie: https://github.khronos.org/glTF-Validator
- npm: https://www.npmjs.com/package/gltf-validator
- Lijst van detecteerbare fouten: ISSUES.md in de repo

## Onzeker
- Niet geïnstalleerd of gedraaid; werking en snelheid op de echte assets van EL CARTEL zijn niet gemeten.
- Sommige extensies worden maar gedeeltelijk gecontroleerd (de README noemt KHR_animation_pointer als gedeeltelijk); compressie-extensies zoals meshopt of Draco staan niet in de lijst in de README en worden mogelijk niet inhoudelijk gecontroleerd.
