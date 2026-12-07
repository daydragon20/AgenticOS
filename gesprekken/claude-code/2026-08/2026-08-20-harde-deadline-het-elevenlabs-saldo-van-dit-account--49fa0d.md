---
bron: claude-code
datum: 2026-08-20
titel: "HARDE DEADLINE: het ElevenLabs-saldo van dit account reset op 21-08-20"
beurten: 54
id: 49fa0da4
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "ElevenLabs-deadline 21-08: credits benutten voor stemmen en muziek, Nathans mandaat"
---

# ElevenLabs-credits opmaken vóór de reset (21 aug)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — ElevenLabs-deadline 21-08: credits benutten voor stemmen en muziek, Nathans mandaat

## Kern
- Het ElevenLabs-saldo reset op 21-08-2026 om 14:13 en rolt niet door. Mandaat van Nathan: rationeel beslissen over de credits, maar ze moeten op zijn tegen de deadline, met verschillende soorten muziek, achtergrondgeluiden en sound effects.
- Gemeten echt saldo: 113.723 van 131.000 gebruikt, 17.277 over. Dialoog was uitgeput (alle scènes met een groene kwaliteitspoort al ingesproken), dus alles ging naar muziek en SFX.
- Uitkomst: saldo op tot 1 credit na; grootboek en account komen exact overeen.

## Uitgewerkt
- Grootboek liep 108.335 credits achter (laatste boeking 3 aug); de saldorem dacht 125.612 beschikbaar terwijl er 17.277 stond. Gereconstrueerd en bijgeboekt.
- Batches: A, 26 nieuwe SFX (795 credits, o.a. de hit-ladder die cues leende); B, zes muzieklagen/stems voor de verticale lagen die de runtime al verwacht (6.186 credits); C, 9.198 credits (schatting 9.199); D, extra atmosfeer-variant van 75 s en korte SFX om het saldo leeg te trekken.
- Prijsbasis: ~13,75 credits per seconde muziek, ~31 per SFX.
- Meter-defect gerepareerd: de teller loopt na afloop nog door, waardoor een run als 0 credits werd geboekt; de meter wacht nu tot de teller echt beweegt en breekt snel af bij een kapotte lezing (test van 180 s naar 10,5 s). Twee verouderde assertions in de plafondtest hersteld, roodproef gedaan, 29 tests groen.
- Nieuwe wav-bestanden moeten daarna nog als SoundWave de engine in via `import_generated_audio.py`.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
