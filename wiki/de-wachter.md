# De Wachter

Altijd-aan bewaker voor RAM, **commit**, VRAM en CPU van Nathans pc, plus een wachtrij voor zware klussen. Project: `C:\Dev\WACHTER` (eigen git-repo). Volledig rapport: `C:\Dev\WACHTER\docs\RAPPORT.md`.
Gemaakt op 09/10-10-2026 naar aanleiding van "60 Claude-dingen open, Notion, dingen die dubbel draaien" en de vraag om er Laya in te gebruiken.

## Wat hij doet (en wat niet)

* **Meet** elke 5 s in ±35 ms: commit (niet "beschikbaar RAM": een gemmapt model vult de standby-cache, zie [[Meten wat er echt gebeurt]]), VRAM per proces, CPU, wat voorop staat en hoe lang Nathan niets deed.
* **Herkent eenheden** (een Claude-sessie met al haar kinderen, JARVIS' model, een app) via Claude's eigen statusbestand (`sessions\<pid>.json`: `busy`/`idle`, naamsbron, soort, berichtenkanaal) en afstamming, **nooit op naam of pad alleen**.
* **Modi:** `waarnemen` (alleen kijken), `zacht` (standaard: zuinig zetten van rustige processen van stille sessies, inkrimpen bij RAM-tekort, MCP-wezens opruimen) en `actief` (ook sluiten, onder strenge voorwaarden).
* **Sluit nooit een Claude-chat.** Alleen een achtergrondjob (`kind: bg`, naam door de job zelf, geen berichtenkanaal) komt in aanmerking, pas bij minder dan 4 GB commit vrij, als Nathan zelf ook 30 min niets deed.
* **Wachtrij** (`127.0.0.1:8391`, clients voor Python, PowerShell, Node; fail-open): voorrangsklasse + veroudering + korte-klus-bonus + modelhergebruik + deadline; een zware GPU-klus tegelijk; aanvullen zonder de bovenste op te houden.

## De cijfers

* Simulatie, 161 klussen over 2 uur: interactieve klussen wachten gemiddeld **65 s tegen 1238 s** bij FIFO, modelwissels 35 tegen 36, totale doorlooptijd 139 tegen 142 min.
* Machine 10-10: commit 92% van 69 GB; JARVIS' model 15,9 GB; Epic Games Launcher 5,4 GB; MCP-servers die elke sessie zelf start samen 1,4 GB (pdf: 781 MB in 4 sessies).
* 306 geautomatiseerde controles in negen proeven; ronde 24-41 ms, 51 MB, ±0,6% van een kern. Drie onafhankelijke keuringen (26 + 17 + 6 bevindingen, alle verwerkt).

## Laya (eerlijk)

Gemeten op "komt een stille sessie terug?" (2118 momenten, 66 sessies: de stilteduur zelf is het signaal, AUC 0,78; Laya's encoder +0,009, niet aantoonbaar) en op "wat is de voorrang van deze aanvraag?"
(148 families, 1952 voorbeelden: trefwoordenmodel **63%**, Laya-encoder **46%** op voorrangsklasse). Leercurve vlakt af bij ±40 families: het ligt niet aan te weinig data of een te klein model maar eraan dat de tekst de voorrang niet bepaalt.
**Laya is niet aangesloten**; wie voorrang wil geeft `klasse=` mee, `eigenaars.json` dekt de vijf eenduidige eigenaars. De **spijtmeter** legt uitkomsten van deze machine vast zodat een model later op echte gegevens kan leren.

## Lessen die erin zitten

Zie [[Meten wat er echt gebeurt]] en de geheugenstukken *sluiten-op-positief-bewijs* en *wachter-project*. De kern: (1) kies de maat waarop de ingreep werkt (commit, absoluut), (2) "geen bewijs van een gesprek" is geen bewijs van een hulpsessie,
(3) 107 groene eigen proeven vonden 0 van de 26 gaten die een keurmeester met vijandige invoer vond: laat de keten aanvallen, niet alleen de functie.
(4) Een reparatie op één werkwoord dekt de andere niet: na keuring 1 doodde de Wachter geen kinderen van een sessie meer, maar zette hij JARVIS' model of Unreal onder een
stille sessie nog wél zuinig (keuring 2, N-01). De oorzaak zat in de herkenning (een sessie claimde alles onder zich), dus daar is het nu opgelost, met een tweede slot in het beleid.
(5) Een nieuwe serverregel ("past nooit: meteen afwijzen") brak een oud clientpad ("404 = opnieuw aanmelden"): 7506 aanvragen in 25 s. Toets een wijziging altijd ook door de ogen van de oudste client.
(6) Drie keuringen en 306 groene controles, en toch vond de eerste echte start in één ronde een onware melding: "Notion stil sinds 5,9 u", uit een staatbestand van zes uur eerder,
toen de Wachter niet keek. Wat je niet zag, mag je niet "stil" noemen. Een live start is een meting die geen proef vervangt.

## Stand

Live sinds 10-10-2026 15:03 in modus `zacht` (geplande taak "Wachter"). Keuring 3: geen P0/P1; `actief` wacht op live-uren, spijtgegevens en Nathans akkoord.

## Gebruik

`python -I C:\Dev\WACHTER\start.py status|sessies|droog|wachtrij|stand|acties|spijt|modus <m>|pauze|hervat|stop`. Kill-switch: bestand `data\STOP`. Zie [[schijfruimte-analyse-2026-10-09]] voor de opslagregels waar dit onder valt.
