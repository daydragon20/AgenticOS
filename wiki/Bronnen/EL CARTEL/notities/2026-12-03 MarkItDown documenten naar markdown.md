---
bron: https://github.com/microsoft/markitdown
aanvulling: https://github.com/microsoft/markitdown/tree/main/packages/markitdown-mcp; https://platform.claude.com/docs/en/build-with-claude/pdf-support
vondst: https://www.tiktok.com/@ericsocal/video/7708078465106398478
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: tool (documenten omzetten naar Markdown voor een agent)
licentie: MIT (Microsoft)
commercieel: ja
tags: [el-cartel, bron]
---

# MarkItDown: documenten naar Markdown

## Wat het is
MarkItDown is een Python-bibliotheek en CLI van Microsoft (MIT, ongeveer 200k sterren). Ze zet bestanden om naar Markdown: PDF, Word, Excel, PowerPoint, afbeeldingen, audio, HTML, CSV, JSON, XML, ZIP, EPUB en YouTube-links (transcript via een optionele extra). Python 3.10 tot 3.14.

De MCP-server bestaat echt: het pakket `markitdown-mcp` geeft één tool, `convert_to_markdown(uri)`, voor http-, https-, file- en data-URI's. Het draait standaard via STDIO, of via HTTP/SSE op localhost.

## Wat klopt en wat niet
- **"Tot 70 % minder tokens"** staat niet in de README. Daar staat alleen dat Markdown "token-efficiënt" is. De percentages online lopen van 30 tot 80 % en komen van blogs en van de eigen README van andere tools, zonder vaste methode.
- **Waar de winst echt vandaan komt:** volgens de docs van Claude wordt elke bladzijde van een PDF als **afbeelding** verwerkt, naast de tekst. Een PDF met veel tekst wordt als Markdown dus veel kleiner. Bij grafieken, tabellen en opmaak gaat er dan wel betekenis verloren.
- **Veiligheid** (eigen waarschuwing van Microsoft): MarkItDown leest en schrijft met de rechten van het proces. De MCP-server heeft **geen authenticatie**, kan elk bestand lezen waar de gebruiker bij kan, en haalt URL's op. Bind hem nooit aan een ander adres dan localhost. Microsoft raadt een sandbox aan.
- Beschrijvingen van afbeeldingen, transcriptie en Azure Document Intelligence gebruiken diensten op het web.

## Waarom waardevol
- De bronnenjager en de wiki lezen papers, GDC-slides en handleidingen (zie de MSFS-primer en de Dupuy-paper in deze map). Als Markdown kost een tekst-PDF minder context, en Nathans werkregels zeggen: zoek eerst en lees gericht.
- Ook nuttig voor EXAMENCOMMISSIE_OS (cursussen in PDF en Word) en voor Excel- of PowerPoint-bestanden van oma's ETF-werk.

## Hoe te gebruiken (een lat, nooit namaken)
- **Meet eerst.** Neem drie echte PDF's (een paper, slides en een handleiding). Tel de tokens als PDF en als Markdown met dezelfde tokenteller (`/usage` of de token-count-API). Laat dan een verse agent dezelfde drie vragen beantwoorden uit elke versie. De winst telt alleen als de antwoorden even goed blijven.
- Gebruik het voor tekst. Hou de PDF waar opmaak, grafieken of tabellen de inhoud dragen.
- Liever de CLI dan de MCP-server: een CLI kost geen vaste context, en Nathans eerdere notitie over verbruik zegt "CLI boven MCP". Wil je toch de MCP-server, dan alleen via STDIO en met beperkte rechten.
- Vergelijk met `defuddle` uit de obsidian-skills (alleen webpagina's) voor je twee tools naast elkaar installeert.
- Niets installeren vanuit deze notitie.

## Links
- Repo: https://github.com/microsoft/markitdown
- MCP-server: https://github.com/microsoft/markitdown/tree/main/packages/markitdown-mcp
- Claude-docs, PDF-ondersteuning: https://platform.claude.com/docs/en/build-with-claude/pdf-support
- TikTok: https://www.tiktok.com/@ericsocal/video/7708078465106398478
- Verwant: [[notities/2026-12-03 obsidian-skills en kepano vault-regels]] (defuddle), [[notities/2026-12-03 skill-creator en grilling uit vijf Claude-skills]] (waar het tokenverbruik zit)

## Foto's
![[kijkers/beelden/tt-7708078465106398478-1.jpg]]

## Onzeker
- De video heb ik niet bekeken (TikTok gaf geen tekst). De claim van 70 % komt uit de melding van de kijker.
- Geen onafhankelijke meting gevonden. Het bekendste voorbeeld (een PDF van 15 bladzijden: ~48.800 tokens tegen ~10.800 als Markdown, -78 %) komt uit de README van een ander hulpmiddel (tokendiet), niet uit een onafhankelijke test.
- Hoe goed MarkItDown Nederlandse PDF's met kolommen of formules omzet, is niet getest.
- De versie van vandaag staat niet op de repo-pagina.
