---
bron: https://gafferongames.com/post/fix_your_timestep/
datum: 2026-12-06
thema: 8 Vliegen en landen voelt echt (ook 9 Prestaties op zwakke laptops)
soort: klassiek artikel (Glenn Fiedler, 10-06-2004) met een aanvulling uit de Godot-handleiding over fysica-interpolatie
licentie: Gaffer: geen licentie vermeld, alleen "Copyright © Glenn Fiedler, 2004 - 2026"; alleen samenvatten en de formule als idee. Godot-documentatie: CC BY 3.0 (LICENSE.txt in godotengine/godot-docs gelezen; toe te schrijven aan "Juan Linietsky, Ariel Manzur and the Godot community").
commercieel: onbekend voor Gaffer (we nemen niets over); ja voor Godot-docs met bronvermelding
tags: [el-cartel, bron]
---

## Wat het is
Het bekendste artikel over de spelloop: Glenn Fiedler legt uit waarom je fysica op een vaste tijdstap draait, los van de beeldsnelheid, en hoe je daarna tussen de twee laatste toestanden interpoleert om een gladde weergave te krijgen. De laatste variant in het artikel gebruikt een stap van 0,01 s (100 per seconde), begrenst de tijd van een beeld op 0,25 s, telt de overgebleven tijd op in een accumulator en rendert een mengsel `huidig * alfa + vorig * (1 - alfa)` waarbij alfa de rest van de accumulator gedeeld door de stap is. Aanvulling: de Godot-pagina "Introduction to physics interpolation" (documentatie van de ontwikkelversie 4.7, laatste wijziging van het bronbestand 25-08-2026) legt dezelfde gedachte voor een moderne engine uit, met het voorbeeld van 10 fysica-stappen per seconde bij 60 beelden per seconde, waar elke positie zes beelden lang blijft staan.

## Waarom waardevol voor EL CARTEL
- **Dit is de reden achter "vliegen voelt hetzelfde op elke laptop":** een vliegmodel dat op de beeldsnelheid draait, gedraagt zich anders bij 30 en bij 144 beelden per seconde. Godot zegt het scherp: een racefysica die is ontworpen voor 60 stappen per seconde, gedraagt zich volgens de pagina volkomen anders bij 10; je test op 60 en het breekt bij de speler, en zulke fouten zijn moeilijk te reproduceren. Een vaste stap maakt een test van het vliegmodel herhaalbaar (zelfde invoer, zelfde uitkomst); Gaffer zegt zelf dat een half vaste stap met een kleine restwaarde goed genoeg is voor de meeste spellen, maar niet exact hetzelfde door de beperkte precisie van drijvende komma. Dat past bij onze meetlat (metingen, nulparen).
- **De grens van 0,25 s per beeld is de bescherming tegen de "spiral of death"** (zo noemt het artikel het) op een zwakke laptop: als de simulatie niet bijhoudt wat haar wordt gevraagd, probeert de lus steeds meer stappen te doen en loopt vast. Een maximaal aantal stappen per beeld laat het spel vertragen, wat volgens het artikel beter is dan het doodlopen, zeker bij een tijdelijke piek.
- **Interpolatie is nodig bij elke weergave die sneller loopt dan de fysica,** en geeft een gladde camera en vliegtuig bij 144 Hz-monitoren. Godot noemt de prijs: je ziet het object één stap in het verleden, wat een kleine extra vertraging op de invoer geeft (volgens de pagina meestal niet merkbaar, maar het kan tellen in snelle spellen). Extrapoleren (vooruitgokken) heeft eigen nadelen: verkeerde voorspellingen en zichtbaar schokken. De pagina raadt aan om voor de camera bij snelle invoer interpolatie uit te zetten of een andere aanpak te gebruiken.
- **Verband met de rest:** de vaste stap per beeld staat al genoemd in notities over opnames voor trailers en over fysica-engines; hier is de bron zelf.

## Hoe te gebruiken
Als meetlat en als vaste eis in het ontwerp van de spelloop: de fysica (vliegmodel, drijvers, Rapier) draait op een vaste stap met accumulator en bovengrens; weergave en camera lezen de geïnterpoleerde toestand. Eenvoudige test: speel dezelfde opgenomen invoer af bij 30, 60 en 144 beelden per seconde en vergelijk de eindpositie. Niet "namaken uit Godot": de Godot-pagina is voor de eigen engine (en zegt niets over three.js); neem alleen de gedachte.

Voor een vliegtuig: het artikel zelf zegt dat je bij volledige 3D-starrelichaamsdynamica de oriëntatie als kwaternion bewaart en met een sferische lineaire interpolatie (slerp) tussen vorige en huidige mengt.

## Links
- Artikel: https://gafferongames.com/post/fix_your_timestep/
- Godot: https://docs.godotengine.org/en/latest/tutorials/physics/interpolation/physics_interpolation_introduction.html (bron: `tutorials/physics/interpolation/physics_interpolation_introduction.rst` in godotengine/godot-docs)
- Verwant: [[notities/2026-12-04 Fysica-engine van nul als meetlat]], [[notities/2026-12-03 Voertuigfysica in three.js cannon-es Jolt en Rapier]]

## Onzeker
- Het artikel is van 2004; de kern is niet verouderd, maar er staat geen meting van de kosten of van frametijden in, en de voorbeelden zijn voor een bureaubladspel in C++.
- Voor de exacte waarde van de stap voor EL CARTEL (0,01 s? 1/60 s? 1/120 s?) geeft geen van beide bronnen een antwoord; dat is een eigen meting op ons vliegmodel en de zwakste laptop.
- De Godot-pagina is de documentatie van een ontwikkelversie; wat er staat over de camera is kort en wijst voor details door naar een andere pagina die ik niet las. Het "teleport"-geval (een object plotseling verplaatsen zonder interpolatie) staat niet op deze pagina.
- Rapier of cannon-es hebben hun eigen vaste-stapmechanisme; of dat met deze lus botst, is niet nagegaan.
