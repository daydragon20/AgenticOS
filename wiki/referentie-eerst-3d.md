# Referentie-eerst (3D, Blender)

Getest 19-11-2026: de werkwijze van [anymachine](https://github.com/apekshik/anymachine) (MIT) voor voorwerpen met
veel onderdelen. Het staat nu als **optioneel hulpmiddel** in de 3D-pijplijn (`C:\Dev\3D_PIPELINE\PIPELINE.md` §8 en
`Tools\referentie_eerst\`), niet als regel.

## Kern
Eerst een beeld van alle kanten → onderdelenlijst als kop van het bouwscript → model vanuit dezelfde zes richtingen
naast het beeld renderen → tweede ronde. Detail onder ~8 mm alleen in de bake; driehoeken en maat laten controleren.

## Bewijs
A/B op een kabelhaspel met dezelfde onderdelenkit: A (alleen tekst) 1.444 driehoeken, ruwe lijn, aandrijving fout;
B1 (methode) 6.778, vijf fouten; B2 (na de vergelijkingsrender) 7.878, alle vijf opgelost, niveau van de makers
(3.780). De vergelijkingsrender is de stap die werkt. Valkuil: zonder budget verdubbelden de driehoeken. Hun eigen
scripts: 23/24 draaien onveranderd in Blender 5.2, exact reproduceerbaar; proef-bake lokaal 23 s.

## Gereedschap
`vergelijk.py` (Blender, ~10 s): elk .glb/.blend naast een referentiebeeld + `vergelijk.json` met driehoeken, maatfout
en `over_budget`.

Zie ook: [[gratis-afbeeldingen-api-gemini-alternatief]] (beelden maken is bijna gratis-loos op dit account),
[[schijfruimte-analyse-2026-10-09]].
