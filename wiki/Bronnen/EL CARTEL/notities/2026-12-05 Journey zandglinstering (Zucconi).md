---
bron: https://www.alanzucconi.com/2019/10/08/journey-sand-shader-5/
datum: 2026-12-05
thema: 7 Tropische eilanden, oceaan, wolken en mist (ook 9 prestaties)
soort: techniek (tutorial, deel 5 van 6 over de zandshader van Journey)
licentie: © Alan Zucconi; op de pagina: tutorials vrij te gebruiken voor je games mits naamsvermelding. Het volledige Unity-pakket zit achter Patreon, voorwaarden daarvan niet gelezen.
commercieel: ja (met naamsvermelding, voor de techniek uit de tutorial)
tags: [el-cartel, bron]
---

## Wat het is
Alan Zucconi ontleedt in zes delen hoe het zand in Journey (thatgamecompany) is opgebouwd: diffuus, zandnormalen, spiegeling, glinstering en ribbels. Deel 5 is de glinstering: elk stukje zand krijgt via een ruistextuur een willekeurige "spiegeltje"-richting, het zonlicht wordt daarop gespiegeld, en alleen waar die weerkaatsing bijna recht in de camera valt, licht een pixel op. Een bloom-pass maakt er daarna sterretjes van.

## Waarom waardevol voor EL CARTEL
- De ronde van 04-12 vond geen open bron voor zonneglinstering. Dit is geen water, maar wel het strand: wit koraalzand dat fonkelt als je laag over een eiland scheert of op het strand taxiet. Journey wordt algemeen gezien als het beste zand in een game; dat is de lat.
- Spotgoedkoop en dus goed voor zwakke laptops: één textuurlezing, één `reflect`, één inproduct en een drempel per pixel, en het hergebruikt de bloom die er toch al is. Geen extra pass.
- De glinstering hangt aan de lichtrichting en niet aan toeval per frame, dus ze blijft stabiel en "kruipt" mee als de camera beweegt, in plaats van te flikkeren. De tutorial noemt ook een knop om glinstering alleen 's nachts (maanlicht) te tonen door te schalen met de hoogte van de lichtbron.

## Hoe te gebruiken
Meetlat en recept, geen code om over te nemen: de Cg-code is voor Unity en de techniek is in een paar regels zelf in een three.js `onBeforeCompile` of TSL-node te schrijven. Wel Zucconi vermelden in de aftiteling, zoals de pagina vraagt. Proef: een strandtegel met en zonder glinstering op zonsondergangshoogte, met de echte bloom, en kijken of het bij 0,5 resolutie-bloom niet in ruis verandert.

## Links
- Deel 5 (glinstering): https://www.alanzucconi.com/2019/10/08/journey-sand-shader-5/
- De reeks begint bij deel 1 "A Journey Into Journey's Sand Shader" op dezelfde site
- Verwant: [[notities/2026-12-02 web-ocean WebGPU oceaan met schuim]] (glinstering op open water), [[notities/2026-12-04 scottstts kustbranding met swash en nat zand]]

## Onzeker
- Het is voor zand, niet voor water. Voor maan- of zonglitter op de zee is dit niet het juiste model: daar komt glinstering uit de golfhellingen (zie web-ocean). Hoogstens als extra fonkel op nat zand bij de vloedlijn.
- Geen getallen: geen drempelwaarde, geen textuurgrootte, geen kosten in ms. De drempel moet je zelf afstellen.
- In de getoonde code is de tekenconventie verwarrend (de commentaarregel zegt dat kleine R·V de sterke glinstering is, en een lezer merkte op dat de aanroep zonder argumenten staat). Bij eigen implementatie de richting van L en V zelf controleren.
- Uit 2019; de techniek is tijdloos, maar het Patreon-pakket en de voorwaarden ervan heb ik niet bekeken.
