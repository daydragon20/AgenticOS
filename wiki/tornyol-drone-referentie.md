---
aliases: ["Tornyol drone referentie"]
tags: [tornyol, threejs, film]
---

# Tornyol drone referentie

Wat er echt bekend is over de Tornyol-drone (onderzoek 26-09-2026) — gebruikt voor [[Tornyol Cinematic]].
Eerst dit lezen vóór je de drone of de mug opnieuw bouwt: de eerste versie was fout omdat ze op aannames rustte.

## Het bedrijf en het toestel
- Frans (Parijs), opgericht door **Alex Toussaint** en **Clovis Piedallu**; Y Combinator Fall 2025.
- **40 gram** micro-drone (whoop-klasse, 75 mm wielbasis), patrouilleert een zone, onderschept muggen in de lucht en
  vernietigt ze met de propellers; landt zelf op een **basisstation** om te laden (24/7). Max 3 min per vlucht,
  bereik tot 8 m, zone tot 2 ha. Prijs $1.100 of $50/maand.
- **Detectie:** ultrasone sonar leest de vleugelslag-signatuur (onderscheidt muggen van bijen/vliegen).
- **LeSonar2:** 32 ultrasone zenders + 380 microfoons + Artix-7 FPGA. **Die zitten in het LAADSTATION, niet op de
  drone** (vondst van het VITA_ET_PAX-onderzoek). Het paneel op de drone is een tri-axiaal **vakwerk** (rooster),
  géén zenderpaneel.
- Kleuren: **zwart**, rood, oranje. Elke meetbare foto toont zwart → de film gebruikt zwart.
- Geen LED's, geen logo, geen emissie op de drone (gemeten op de persfoto's).

## Vorm (gemeten, `C:\Dev\VITA_ET_PAX\blender\A11_tornyol\spec\BOUWBLAD_A11.md`)
- Ijkmaat D = 43 mm (ringdiameter). Totaal **95 × 95 × 24 mm**.
- Vier **losse** ringguards (raken elkaar niet, 9 mm spleet), wand 1,08 mm × 4,3 mm hoog, stadium-doorsnede.
- **Propellers klein**: 28 mm in een ring van 41 mm (geen nauwsluitende ducted fan), 3 brede peddelbladen,
  doorschijnend mat kunststof (transmissie 0,80), naaf ook kunststof — het zilver is de motor eronder.
- Motor: getrapte cilinder Ø 7,2 mm, nikkelkleur, **grijze** (niet koperen) wikkelingen door sleuven.
- Landingsbeugels: gesloten haarspeldlussen (buis Ø 2,15 mm) onder elke ring, teen 9 mm onder het midden.
- Armen: brede platte gebogen bladen die omhoog naar de romp lopen.
- Romp: druppelvormig 45 × 21 mm; vakwerkpaneel (plectrumvorm, maaswijdte 2,18 mm, ~100 driehoekige mazen,
  bleke bodemplaat erachter) op de voorste rug, 30° gekanteld, punt naar voren.

## De mug (`C:\Dev\VITA_ET_PAX\blender\A10_mug\spec\BOUWBLAD_A10.md`)
Culex pipiens ♀: lichaam 5,5 mm, vleugel 3,75 mm, achterpoot 1,5 × lichaamslengte, snuit 2,06 mm met 30° knik
omlaag, spoelvormig achterlijf (breedst op 67 %, spits), lichte **basale** banden in de schubben, facetogen met
**ronde lenskapjes** (geen honingraat), vleugelslag 350 Hz met slechts 40–45° slaghoek.

## Bronnen
- tornyol.com (productvideo's, renders met een rode drone bij zonsondergang)
- New Atlas, 26-07-2026 — https://newatlas.com/drones/tornyol-mosquito-hunting-drone/ (persfoto's zwarte drone)
- DroneXL, 18-07-2026 — prototypefoto in de hand (zwart whoop-frame, blauwe motoren, doorzichtige props)
- Y Combinator launch — https://www.ycombinator.com/launches/Omt-tornyol-micro-drones-that-kill-mosquitoes
- Referentiebeelden lokaal: `C:\Dev\TORNYOL_CINEMATIC\docs\ref\`

## Les
Een drone die "er als een drone uitziet" is niet de Tornyol. Eerst de echte foto's en een maatvast bouwblad,
dan pas modelleren. Het VITA_ET_PAX-onderzoek (13 meters, 2 bouwbladen) is de beste bron; neem de **metingen**
over, niet per se de geometrie. Zie [[Werkwijze visuele QA]].
