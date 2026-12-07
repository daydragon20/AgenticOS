---
bron: https://github.com/boona13/mykonos-island-voxels
melding: https://x.com/aiiii498/status/2128469308191961205
datum: 2026-12-03
thema: 6 AI-agents die games bouwen (bouwspec en samenhangende look) en 11 browsergames die indruk maken
soort: kleine browsergame (open source) met de bouwprompt erbij
licentie: MIT (code en PNG-assets volgens de README); geluiden "apart gemaakt", licentie per bestand niet vermeld
commercieel: code en PNG's ja (MIT); geluiden onbekend
tags: [el-cartel, bron]
---

# Mykonos Island Voxels: één bouwspec, eigen assets, één look

## Wat het is
Een kleine browsergame om een Grieks eiland te bouwen op een raster van 14 bij 14: witte huisjes, blauwe koepels, windmolens, olijfbomen, kasseipaden en water. Geen doelen, geen score. Ongeveer 1.100 sterren, één commit.

- **Geen voxels en geen 3D**, ondanks de naam. Het is een isometrische 2D-weergave op een canvas, met lagen die in een cache staan (achtergrond, terrein, vaste objecten) en alleen de bewegende tegels opnieuw tekent.
- Gewoon JavaScript met ES-modules: geen bundler, geen framework, geen `node_modules`.
- Meer dan 75 PNG-assets in één stijl, die volgens de README "voor dit project gemaakt" zijn. Opslaan in `localStorage`, aanraakbediening voor gsm.
- In de repo staat het bouwbestand `mykonos_voxel_builder_prompt.md`: de opdracht aan een agent. Die vraagt eerst een script dat alle assets als PNG genereert, verbiedt elke stock-, plaatshouder- of emoji-grafiek, legt de kleuren en het gevoel vast (witte kubussen, kobaltblauw, beige steen, turkoois water, roze bougainville, zachte schaduwen, crèmekleurige achtergrond), somt elke asset-groep op en vraagt een vaste indeling in modules.

## Waarom waardevol
- **Samenhang verslaat omvang.** Een blogpost (maxrave.dev) prijst het omdat het "bewuster aanvoelt dan veel grote webapps". Dat komt door één strak kleurenpalet en één soort asset, niet door techniek. Dat is de les voor EL CARTEL, waar losse assets uit veel bronnen snel een rommelige look geven.
- **Verbod op plaatshouders in de opdracht.** "Alleen assets die bij dit project horen, nooit een placeholder" is een harde regel die een agent anders vaak breekt.
- Een voorbeeld van een volledige bouwspec in één bestand, met stijl, asset-lijst, bediening en modules.

## Hoe te gebruiken (een lat, nooit namaken)
- Lat voor een EL CARTEL-brief over een gebied: een palet in woorden én hex-codes, een volledige lijst van wat er moet staan, en "geen plaatshouders, geen losse stijl". Leg het eindbeeld naast een referentie.
- Het mist wat Nathan wél eist: er staat geen "klaar als" in en geen meting. Neem de stijlregels als voorbeeld, niet de opbouw.
- De code en assets zijn 2D-PNG's en niet bruikbaar in een 3D-wereld. Niet overnemen.
- Niets gedownload of gedraaid.

## Links
- Repo: https://github.com/boona13/mykonos-island-voxels
- Bouwprompt: https://raw.githubusercontent.com/boona13/mykonos-island-voxels/main/mykonos_voxel_builder_prompt.md
- Speelbaar (volgens een blog): https://mykonos-island-voxels.netlify.app
- Blog: https://maxrave.dev/articles/mykonos-island-voxels-makes-a-tiny-browser-toy-feel-more-intentional-than-many-full-size-web-apps
- Verwant: [[notities/2026-12-03 MANIFEST skill één klok en manifest]], [[notities/2026-12-03 xikhar papercraft skill meetlus]]

## Foto's
Geen.

## Onzeker
- De X-post heb ik niet kunnen openen. De repo heb ik zelf gevonden via een zoekopdracht en de GitHub-pagina.
- Hoe de assets gemaakt zijn (met een script, met een beeldmodel of met de hand), staat niet in de README. De prompt vraagt een script, maar of dat echt gebruikt is, is niet te zien.
- De licentie van de geluiden staat er niet bij.
- Of het echt door een agent uit die ene prompt gebouwd is, zegt de repo niet. Het is één commit, dus de geschiedenis is niet te volgen.
