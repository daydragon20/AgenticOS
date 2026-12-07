---
bron: claude-code
datum: 2026-08-06
titel: "bouw verder aan de bolwerk game en gebruik de bible: dit is de bible: "
beurten: 163
id: c6788ac5
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Bolwerk-game verder bouwen volgens bible op GitHub"
---

# Bolwerk-game verder bouwen volgens de bible

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - BOLWERK]] — Bolwerk-game verder bouwen volgens bible op GitHub

## Kern
- Nathan vroeg Claude Code om verder te bouwen aan de Bolwerk-game volgens de bible, op de bestaande modulaire code in de GitHub-repo (niet op de losse lokale single-file herbouw).
- Eerst werd een tak `bible` gebruikt, zodat main en bolwerk.vercel.app ongemoeid bleven. Daarna vroeg Nathan om de rest af te werken en te deployen: dat staat live op https://bolwerk.vercel.app.
- Op de vraag of de hele bible af is, was het eerlijke antwoord: nee, 5 van de 12 mijlpalen volledig. Nathan zette daarop een `/goal`: de hele game afmaken volgens de bible, pas stoppen als het klaar is en dan deployen.

## Uitgewerkt
Gebouwd en getest:
- Mijlpaal 5 (Regisseur): vaste golven vervangen door een drukbudget-leger dat counteren op wat hij zag (muren geven stormrammen, torens zonder veldleger geven verwoesters, schutters geven berserkers, een leger op één hoop geeft warlocks). Zonder zicht koopt hij willekeurig.
- Mijlpaal 6 en 6.5 (Voorposten): vanaf golf 6 een konvooi (20 s vooraf aangekondigd, 60 s met academie) dat groeit tot baken, voorpost, belegeringsbastion en bruggenhoofd, met patrouilles, artillerie en verdorrende akkers.
- Mijlpaal 3: upgradeketens tot niveau 5, met bouwersketen en militie uit de woontoren.
- Mijlpaal 7: Supreme Commander-besturing (shift-wachtrij, attack-move, patrouille, controlegroepen, strategische zoom).
- Mijlpaal 12: tutorialhints en eindscherm "je stad in cijfers".
- Ook: Codex met kennisknopen (sleutel opent een tak, boek koopt een knoop), Orde van de Zon, eindige voorraad en omvallende bomen, vaste tijdstap.
- Nog open: kruiers die grondstoffen fysiek dragen, SoA-datastructuren en workers, en de balanspas.
- Werkwijze: telkens nulmeting op de originele versie om te bewijzen dat nieuwe wijzigingen niet slechter zijn.

## Over Nathan
- Wil dat Claude doorbouwt en eerlijk meldt wat nog niet af is; zet een doel dat pas stopt als het klaar is.
- Besliste duidelijk: eerst bouwen, niet deployen tot het genoeg is.
