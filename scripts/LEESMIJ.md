# Schijf-gereedschap (09-10-2026)

Klein gereedschap uit de schijfopruiming. Alles is veilig bedoeld: meten eerst, verwijderen alleen met een
expliciete map-grens, en elke verwijdering komt in AgenticOS\schijf-verwijderd.log.

| Bestand | Doet |
|---|---|
| dirsize.py <pad> [diepte] [min_MB] | groottes per map, parallel, volgt geen junctions, telt OneDrive-placeholders niet mee |
| weg.py --log L --reden R --onder P [--doe] pad... | verwijdert alleen binnen --onder, weigert wildcards en de grensmap zelf, meet vrij voor/na |
| ontdubbel.py LOG origineel duplicaat ... | volledige SHA-256, daarna atomair een hardlink: beide paden blijven werken |
| dedupe_map.py [--doe LOG] map... | idem voor een hele map met identieke bestanden (screenshots, renders) |
| schijf_admin.ps1 [-Instellingen] | het deel dat admin vraagt: meten, componentopslag, Docker-schijf comprimeren; met -Instellingen ook hibernate uit (pagefile blijft ongemoeid: commit-lading 92%) |

Valkuil die we tegenkwamen: Python's os.stat wist het ReparsePoint-bit van OneDrive-bestanden, dus een
telling van "gesynchroniseerde" bestanden met Python gaf 0. Gebruik PowerShell (Attributes -band 0x400).

