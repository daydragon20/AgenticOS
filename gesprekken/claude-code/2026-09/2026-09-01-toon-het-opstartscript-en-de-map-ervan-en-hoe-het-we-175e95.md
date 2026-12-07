---
bron: claude-code
datum: 2026-09-01
titel: "toon het opstartscript en de map ervan en hoe het werkt dat het meteen"
beurten: 3
id: 175e95a8
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Nathan wil opstartscript tonen: hoe het automatisch start bij pc-aanzet, plus de map."
---

# Het opstartscript van de autonome lus (wachthond)

> Onderwerp: [[Onderwerp - Programmeren-en-tools]] — Nathan wil opstartscript tonen: hoe het automatisch start bij pc-aanzet, plus de map.

## Kern
- Nathan wilde zien welk script vanzelf start als de pc aangaat, hoe dat werkt, en de map open hebben.
- Claude opende `C:\Dev\ECLIPSE_GDD\Eclipse\Tools` in Verkenner. Het script is `wachthond.ps1` (205 regels).

## Uitgewerkt
Werking van `wachthond.ps1`, in volgorde:
1. Ligt er een `.claude\STOP`, dan niets doen (bewuste pauze is geen stilstand).
2. Echte lus-sessies tellen via `lus_sessies.ps1`; Nathans eigen chat telt niet mee.
3. Hartslag `Eclipse\Saved\sessie_login.txt`: ouder dan 14 uur betekent stil.
4. `check_voortgang.py`: leeft er iets maar komt er 4 uur geen commit, dan ook stil.
5. Is er iets stil, dan opent `start_nieuwe_chat.ps1 -Terminal` een verse Claude-sessie in Windows Terminal.

Hij maakt zelf nooit iets dood en doet geen dagafsluiting; hij houdt alleen de hartslag erin. Het deel over hoe hij bij het opstarten vuurt, is afgekapt in de notitie.

## Verwant
[[controletoren-eclipse|Controletoren ECLIPSE]] [[eclipse-webgame|ECLIPSE webgame]]
