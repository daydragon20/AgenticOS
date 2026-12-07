---
bron: https://github.com/GuestGD/threeSBML
datum: 2026-12-03
thema: 4 Realistische mensen en menigtes op het web
soort: repo (three.js WebGL2-demo), alleen referentie
licentie: geen LICENSE-bestand (gh meldt geen licentie), dus alle rechten voorbehouden; alleen lezen
commercieel: onbekend (niet kopiëren)
tags: [el-cartel, bron]
---

## Wat het is
Een three.js-demo (WebGL2, three ^0.187, TypeScript) die honderden tot duizenden geanimeerde vijanden tekent met `THREE.BatchedMesh`. Per figuurtype en detailniveau staat de geometrie één keer in de GPU; animaties zijn vooraf gebakken in een gedeelde float-textuur met botten (30 beelden per seconde, kwaternion plus positie) en worden in de vertex-shader afgespeeld. Verder: aparte materialen per detailniveau die 4, 2 of 1 botinvloeden lezen, overvloeien tussen animaties op de CPU alleen op het dichtste niveau, KTX2-textuurarray en Draco-meshes. Er is een livedemo met HUD (fps, draw calls, driehoeken, aantal per niveau). Repo gemaakt 10 augustus 2025, laatste push 2 december 2026 (gh bevestigt), 3 sterren, niet gearchiveerd, geen fork.

## Waarom waardevol voor EL CARTEL
- Het is de meest complete three.js-uitwerking die ik zag van "animatie in een textuur" mét detailniveaus voor de skinning zelf, en het gebruikt de nieuwste three-versie. Dat is precies de keuze voor mensen op een haven die dichtbij, op middelafstand en ver weg verschillend duur mogen zijn.
- De README legt een valkuil uit: skinning-matrices van twee animaties direct mengen rekt de botketens uit; ze mengen daarom de lokale transformaties.
- De HUD toont draw calls en driehoeken per niveau: een kant-en-klare meetlat voor onze eigen menigtepoort.

## Hoe te gebruiken
Geen licentie, dus nooit code kopiëren: alleen lezen en de ideeën zelf opnieuw bedenken. De demo openen en de cijfers noteren mag. De auteur kan om een licentie gevraagd worden (issue), maar dat is een zaak van Nathan, niet van een agent.

## Links
- Repo: https://github.com/GuestGD/threeSBML
- Livedemo: https://guestgd.github.io/threeSBML/

## Onzeker
- De livedemo laadde bij mijn pogingen als lege pagina-titel in de tekstlezer; ik heb hem niet in een echte browser gezien en dus geen fps gemeten. De README-beweringen zijn alleen uit de README en de bestandsstructuur gelezen.
- De figuren zijn vijanden (soldaat, mutant, zombie) in een shooter-achtige demo, geen burgers; herkomst en licentie van die modellen, de textuur en de geluiden zijn niet vermeld (waarschijnlijk uit een bibliotheek zoals Mixamo, niet bevestigd).
- Jonge repo van één persoon met 3 sterren; de README kwam pas op 2 december 2026. Stabiliteit onbekend.
- Gebakken botten kosten geheugen per animatie; schaal naar tientallen animaties is niet getoond.
