---
bron: https://wiki.egosoft.com/X%20Rebirth%20Wiki/Modding%20support/Mission%20Director%20Guide/
datum: 2026-12-04
thema: 10 Open-wereld-verhaal en missies
soort: werkwijze (modding-documentatie)
licentie: geen licentie vermeld (EGOSOFT GmbH-wiki); alleen ideeën en structuur gebruiken
commercieel: ja (structuur en ideeën; geen tekst of scripts overnemen)
tags: [el-cartel, bron]
---

## Wat het is
De officiële modding-gids van Egosoft voor de Mission Director, het scriptsysteem dat alle missies in X Rebirth en X4 aanstuurt (de gids zegt zelf dat het systeem in beide spellen hetzelfde is). Missies bestaan uit "cues" in een boom: elke cue heeft condities en acties, en doorloopt vaste toestanden. De pagina is nog onderhouden (laatst gewijzigd 08-10-2026).

## Waarom waardevol voor EL CARTEL
- Een beproefd model voor een missie-engine in een open wereld met duizenden gelijktijdige opdrachten, precies wat een vrachtpiloot met lopende contracten nodig heeft.
- Vijf toestanden per cue: Disabled (ouder nog niet actief), Waiting (controleert condities), Active (voert acties uit, kinderen gaan naar Waiting), Complete, Cancelled (stopt ook alle sub-cues). Dat geeft een duidelijke toestandsmachine voor "opdracht beschikbaar, aangenomen, onderweg, geleverd, mislukt".
- Condities: eerst gebeurtenissen (bv. "geland op eiland X"), dan gewone checks; een check die eenmalig is kiest bij falen zelf tussen annuleren of afronden, een check die blijft lopen krijgt een interval. Dat voorkomt dat je elke frame alles naloopt.
- Instantiëring: een sjabloon-cue maakt per keer dat hij afgaat een kopie met eigen sub-cues, die verdwijnt als ze klaar is. Zo krijg je veel parallelle vrachtcontracten uit één definitie, met de waarschuwing dat timer-cues die steeds instantiëren geheugen lekken.
- Opslaan en laden: bij laden wordt de opgeslagen toestand hersteld en worden de scriptbestanden opnieuw ingelezen; met een versienummer per cue plus "patch"-blokken repareer je oude saves na een update. Dat is een concreet antwoord op "wat gebeurt er met een lopende missie als we het spel bijwerken".

## Hoe te gebruiken
Als meetlat voor het ontwerp van onze eigen missie-engine (in TypeScript, data-gedreven): leg onze toestanden, conditievolgorde, instantie-opruiming en save-migratie naast dit model en noteer waar we bewust afwijken. Geen XML-syntaxis, scripts of tekst van Egosoft overnemen; er staat geen licentie op de pagina. Niet namaken: X4 is een ruimtehandel-sim met een andere schaal; wij hebben minder, verhalender missies nodig.

## Links
- Gids: https://wiki.egosoft.com/X%20Rebirth%20Wiki/Modding%20support/Mission%20Director%20Guide/
- Verwant in deze map: [[2026-12-02 Xu e.a. open-world missieformule]], [[2026-12-03 Watch Dogs 2 onderbreekbare missiescenes]], [[2026-12-03 Rage Quit Test opslaan en herladen]]

## Onzeker
- De gids beschrijft het gedrag, niet het opslagformaat zelf; hoe zwaar een save met veel instanties is, staat er niet in.
- Ik heb de X4-scripts zelf niet bekeken; of spelers missie-bugs na updates ervaren, is niet nagegaan.
- Geen prestatiecijfers (hoeveel cues tegelijk, kosten per check).
