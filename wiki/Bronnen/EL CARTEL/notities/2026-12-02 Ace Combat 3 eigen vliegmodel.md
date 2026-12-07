---
bron: https://deerest-love.neocities.org/ac3/ac3.html
datum: 2026-12-02
thema: 8 Vliegen en landen voelt echt
soort: werkwijze
licentie: onbekend (persoonlijke pagina, geen licentie of code)
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
Een persoonlijke uitleg van een maker die het arcade-vliegmodel van Ace Combat 3 nabouwt in Unity. De methode: gameplay opnemen, beeld voor beeld bekijken, snelheid tegen tijd uitzetten en per curve een regressie (lineair, kwadratisch, logaritmisch) kiezen. Meestal wordt een kwadratische fit genomen, omdat je die voor de tijd kunt oplossen. Een polynoom met 5 termen paste bijna perfect maar was te zwaar.

## Waarom waardevol voor EL CARTEL
- Een echte werkwijze om arcade-vlieggevoel te meten in plaats van te gokken: gedrag van een geliefd spel opnemen en er curves doorheen leggen voor optrekken, remmen, vrijloop, gas-opbouw (ongeveer 1 tot 2 seconden van stationair tot vol gas), luchtweerstand in bochten en draaisnelheid.
- Concrete ontwerpkeuzes: val/stall met een waarschuwingsdrempel en een harde grens waar de besturing wegvalt en de neus zakt; pitch en yaw schalen met snelheid, roll minder; de beweging volgt het gemiddelde van de laatste ±60 frames rotatie (een soort aanloopvertraging die slingerende bochten geeft).
- Dit is precies de meetmethode die past bij "de lat is het beste dat bestaat": zelf een referentiespel meten en daar het eigen model aan toetsen.

## Hoe te gebruiken
Alleen de methode overnemen, nooit de cijfers of het spel nabouwen (geen code of coëfficiënten in de pagina; het zijn plaatjes). Wij meten dan een eigen referentie (opnames van spellen die we willen evenaren, voor eigen gebruik) en kiezen eigen curves voor een tropisch eilanden-vliegspel. Bij publiek delen van opnames: auteursrecht nagaan.

## Links
- Post: https://deerest-love.neocities.org/ac3/ac3.html

## Onzeker
- Geen auteur en geen datum op de pagina; kan ik dus niet op versheid controleren.
- De fitresultaten staan als afbeeldingen; er zijn geen coëfficiënten, dus er valt niets direct te hergebruiken.
- Eén persoon, één spel; of het model "echt" voelt is zijn eigen oordeel. De pagina zegt dat de maker misschien later het spel ontleedt, maar dat is niet gedaan.
- Het is Unity, geen three.js.
