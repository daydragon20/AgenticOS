---
bron: https://sonniss.com/gdc-bundle-license
datum: 2026-12-02
thema: 12 Geluid
soort: bibliotheek
licentie: eigen Sonniss-licentie, versie 2.0 van 27 augustus 2026 (gecontroleerd op sonniss.com): royalty-free, commercieel, geen vermelding; geen herverdeling als geluidsmateriaal; geen AI-training
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
De gratis GDC Game Audio-bundel van Sonniss voor 2026 (volgens de bundelpagina gdc.sonniss.com: 347+ bestanden, 7,47 GB+, vijf zipdelen, zeventien vendors, geen aanmelding nodig) en de licentie die erbij hoort. Deze bundel zit al in `C:\Dev\GELUIDBANK\bronnen\sonniss_gdc2026` (daar: 347 bestanden, ruim 7,5 GB, wat met de bron klopt). Deze notitie gaat daarom over wat de licentie wel en niet toestaat.

## Waarom waardevol voor EL CARTEL
- Voor een browserspel is vooral het verschil tussen "gebruik in het spel" en "herverdelen" belangrijk. Toegestaan: onbeperkt gebruik in persoonlijke en commerciële projecten, aanpassen, verkopen van het afgewerkte spel inclusief de erin verwerkte geluiden, zonder vermelding en zonder looptijd.
- Verboden: de geluiden los verkopen, ze als geluidseffecten verspreiden (ruw, bewerkt of "geherontworpen", ook in een pack, template of SDK) zonder schriftelijke toestemming, en ze gebruiken om AI te trainen of te ontwikkelen. Bewerkte geluiden blijven onder dezelfde beperkingen vallen.
- Voor EL CARTEL betekent dat concreet: de oorspronkelijke WAV-bestanden horen niet in een openbare repo of een openbaar downloadbaar pakket (dat past ook bij Nathans opslagregel: geen groot binair in git). Wat in het spel wordt gebruikt, is toegestaan, maar een spel in de browser levert de bestanden wel aan elke bezoeker. Dat is een grijs gebied, zie Onzeker.
- Er is een regel die de bank zelf raakt: de CLAP-"oor"-index in GELUIDBANK zoekt op tekst. Zoeken is geen training, maar een eigen model finetunen op deze geluiden zou de AI-regel breken.

## Hoe te gebruiken
Als eerste bron voor omgevingsgeluid (wind, zee, industrie, sfeer; de eigen metingen in de GELUIDBANK-README noemen dat als sterke kant). Elk geluid dat in het spel eindigt: bronbestand en vendor noteren in het geluidsregister, zodat een controle later kan. Geen losse uitgave van de geluiden, geen modeltraining. Het is een bron om uit te kiezen en aan te passen, nooit iets om te kopiëren in een openbaar pakket.

## Links
- Licentie: https://sonniss.com/gdc-bundle-license
- Bundel GDC 2026: https://gdc.sonniss.com/
- Archief en eerdere jaren (2015 t/m 2024; er was geen bundel in 2025): https://sonniss.com/gameaudiogdc
- Lokaal: `C:\Dev\GELUIDBANK\bronnen\sonniss_gdc2026\audio\License - GDC Game Audio.pdf`

## Onzeker
- De licentie bepaalt: de versie van de downloaddag geldt. Versie 2.0 geldt voor downloads vanaf 27 augustus 2026. Het lokale licentiebestand heeft datum 28 oktober 2026 (kan de uitpakdatum zijn, niet de downloaddatum). Of de lokale kopie echt v2.0 volgt, heb ik niet nagegaan; het lokale PDF-bestand is niet vergeleken met de online tekst.
- Of het aanleveren van geluiden in een browserspel als "verspreiden als geluidseffecten" telt, staat niet uitdrukkelijk in de licentie. Een spel met ingebouwde geluiden is uitdrukkelijk toegestaan; dat de bestanden uit het netwerkverkeer te halen zijn, is niet behandeld. Bij twijfel Sonniss vragen (zij bieden een eigen licentie op aanvraag).
- Of CLAP-indexeren onder "AI ontwikkelen" valt, is een lezing van mij; de tekst noemt vooral tools die geluidseffecten genereren. Veilig is: indexeren voor zoeken ja, trainen nee.
- Bestandsaantal en gigabytes op de bundelpagina zijn gecontroleerd; bitdiepte, samplefrequentie en categorieën staan er niet, en een volledige lijst heb ik niet gelezen.
- Ik heb geen bestanden gedownload of afgespeeld; alleen pagina's gelezen en de lokale map bekeken.
