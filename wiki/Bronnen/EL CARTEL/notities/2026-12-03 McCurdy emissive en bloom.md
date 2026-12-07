---
bron: https://www.donmccurdy.com/2024/04/27/emission-and-bloom/
datum: 2026-12-03
thema: Duizenden lichten, nacht
soort: artikel
licentie: blogtekst, auteursrecht bij de schrijver (alleen lezen en eigen woorden)
commercieel: onbekend (ideeën vrij te gebruiken, tekst niet)
tags: [el-cartel, bron]
---

## Wat het is
Een blogpost van Don McCurdy (three.js-bijdrager, maker van glTF-Transform) van 2024-04-27 over hoe lichtgevende oppervlakken (emissive) en bloom samen moeten werken. Hij denkt in fysieke eenheden: de emissie in nits, de bloom-drempel ook in nits, en tone mapping (AgX) pas na de bloom.

## Waarom waardevol voor EL CARTEL
- Een stad of haven 's nachts vanuit de lucht leeft van ramen, neonborden en lampen die gloeien. Als die emissie niet ver boven de rest van de scène uitsteekt, gaat ook water- en natte-weg-glans mee bloomen; dat is de typische "alles wazig"-fout.
- Er staan concrete getallen in: kleur `#59BCF3` met emissie van 1 tot 256 nits, AgX met belichting 0,5, bloom-drempel 10 nits en sterkte 0,5. En een rekenvoorbeeld: magenta bloomt nauwelijks omdat de luma-gewichten (0,2126 R, 0,7152 G, 0,0722 B) de groene component zwaar laten wegen.
- Hij zegt duidelijk dat een emissive oppervlak niets rondom verlicht; daarvoor heb je apart licht nodig (lichtkaart, punten, bakken). Dat sluit aan bij de lamplichtkaart van Procedural Tokyo.

## Hoe te gebruiken
Alleen als denkkader en als meetlat voor onze instellingen: eerst belichting en tone mapping vastleggen, dan emissie in lineaire waarden boven de drempel zetten, en testen of alleen de bedoelde dingen bloomen. Geen tekst overnemen. De parameternamen in de post zijn los benoemd; check ze tegen de huidige three.js-postprocessing (onder WebGPU is bloom een TSL-node).

## Links
- Post: https://www.donmccurdy.com/2024/04/27/emission-and-bloom/
- Verwante notitie: [[2026-12-03 Procedural Tokyo lamplichtkaart]]

## Onzeker
- De post noemt geen three.js-versie of exacte bloom-klasse; ik heb de getallen niet zelf in onze scène getest.
- De koppeling "1 eenheid = 1 nit" is de afspraak van de schrijver, geen ingebouwde eenheid van three.js.
- Bron is van april 2024; de principes zijn tijdloos, de API-namen kunnen verschoven zijn.
