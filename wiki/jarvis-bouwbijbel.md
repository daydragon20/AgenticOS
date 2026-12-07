# JARVIS Bouwbijbel

Nathans persoonlijke assistent in `C:\Dev\JARVIS` — lokaal, Nederlands, vijf lagen
(gezicht · stem · ogen · brein · handen). De **bijbel** is
`governance/JARVIS_BIBLE.md`: de wet, tien fasen met meetdrempels, en een keuringsprotocol.

## Hoe er gebouwd wordt

Twee rollen, en ze zijn streng gescheiden.

- **De Bouwer** meet, bouwt de kleinst mogelijke wijziging, valt zijn eigen werk aan, en
  levert in.
- **De Keurmeester** keurt met verse context. Vier oordelen: GECERTIFICEERD,
  VOORWAARDELIJK, AFGEKEURD, WACHT_OP_OWNER. **De Bouwer certificeert nooit zijn eigen
  werk.**
- **Nathan is de laatste controle.** Alleen hij zet iets op "af".

Elke stap krijgt een **getal met eenheid**. Een commando dat zonder fout eindigt is geen
meting. Zie [[Meten wat er echt gebeurt]] voor de lessen die dat heeft opgeleverd.

## De stand, 17-09-2026

| fase | waar het over gaat | stand |
|---|---|---|
| F1 | vangnet, git | dicht |
| F2 | de meetlat | voorwaardelijk — **T118** open, maar 20 van 20 gestipt |
| F3 | snel pad | 6 van 6 punten |
| F4 | stem altijd klaar | 2 van 5 klaar-wanneers |
| F5–F6 | hand, context | nulpunt gemeten |
| F7 | bewaker, router, werker | 0 van 3 werkerkandidaten |
| F8–F9 | toestand, toestemming | nulpunt gemeten |

## De stand, 21-09-2026 — na de zestiende keuring

Zestien keuringen verder. F0 t/m F3 zijn **gecertificeerd**, F4 (stem) en F5 (hand-eerst)
staan open, en **N17 is al negen dagen de enige open P1**: het toestemmingsslot vraagt
*"zit er iemand"* in plaats van *"is er gedrukt"*, en dat is met SendInput waar te maken.

Het zestiende oordeel was **AFGEKEURD** — niet om nieuw werk, maar omdat één reparatie
langs **drie deuren** naar binnen kwam. Dat is het patroon van dit project: een fout zit
zelden op de plek waar je hem vindt.

| wat | was | is |
|---|---|---|
| `duur_s` via vier wegen | 9.600 s tegen 200 (factor 48), en 10.800 tegen niets | **alle vier 200,0 s, 0 % spreiding** |
| de derde stand in `proef_besturing` | 4 van 4 echte handfouten heetten NIET GEMETEN | **14 van 16 gelukt, 2 GEZAKT** — hij kan weer rood staan |
| de "1-op-7" in `proef_poort_werker` | drie ronden "oorzaak niet vastgesteld" | **7 van 7 tegen 0 van 7** — het is een conditie, geen toeval |

## Drie lessen van 21-09 die verder reiken dan JARVIS

**Een getal uit een oud verslag is geen meting.** Twee keer op één dag moest ik een eigen
bevinding intrekken. De scherpste: ik meldde *"de systeemprompt is met 74 % gegroeid, en
~4.450 tokens daarvan kan ik niet verklaren"*. Het bleek dat het oude getal (6.987) niet
de systeemprompt was maar **één onderdeel ervan** — veertien versies lang onveranderd. Het
onverklaarde getal wás het verschil tussen twee noemers. Echte groei: **+102 tokens**.
Zie [[Meten wat er echt gebeurt]].

**Een toevalskans meten waar een schakelaar ligt.** De "1 op 7" die drie ronden rondzong,
was de kans dat het zware model toevallig draaide. Met een stub die de poort bezet houdt:
zeven van de zeven. Wie een verschijnsel als *intermitterend* boekt, stopt met zoeken naar
de schakelaar.

**De meetplek kan het antwoord bepalen.** Vanuit een toolaanroep levert deze machine
**geen invoer af aan Windows**: muis, toetsenbord en `SetCursorPos` verzetten samen nul
pixels en de invoerteller verspringt niet (8.640,9 → 8.641,6 s). Vier verklaringen
getoetst en alle vier weerlegd. Gevolg: N17 is vanaf die plek niet te meten — en een
aanval die niet lukt, is dan geen bewijs dat het slot dicht is.

**De grootste vondst van 17-09, en dezelfde avond gerepareerd:** elke gespreksbeurt
kostte **42,9 seconden**. Geen traag model maar een tijdlimiet van 40 s in de sessielaag —
en daaronder één oorzaak: JARVIS had **twee lijsten met motornamen** die maar
één naam deelden.

```
wat Nathan kon zeggen   fable · astra · groq · groq_derde · abonnement
wat gebouwd kon worden  lokaal · groot · abonnement
```

Vier van de vijf namen werden stil `abonnement`, en `lokaal` — de motor die dezelfde vraag
in 139 ms doet — stond niet eens in zijn lijst. Zijn keuze stond sinds 15-09 op
`groq_derde`, die nergens op uitkwam, dus wachtte elke beurt veertig seconden op een motor
die zweeg. Drie keuringen lang zag niemand het.

Nu is er één lijst, met een controle die bij het **importeren** afgaat zodra de twee
uiteenlopen. Het resultaat, twintig beurten voor en na:

| | voor | na |
|---|---|---|
| tot het eerste geluid (P95) | 43.058 ms | **3.281 ms** |
| tot het antwoord van het model (P50) | 41.974 ms | **3.342 ms** |

**En wat er nu overblijft is de vulzin.** De snelle opening kost 1.271 ms, 74 % van de
tijd tot het eerste geluid; het zoeken erin kost 5 ms en de rest is een modelaanroep. Maar
zij verdient haar plaats: zij wint 2,3 seconden en was in **60 van de 60** beurten sneller
dan het hoofdmodel.

Zie [[Meten wat er echt gebeurt]].

**Wat er op Nathan wacht:** 27 opdrachten staan op *"wacht op Nathan"* — hetzelfde aantal
als op 11-09. Het scherm toont ze inmiddels wel (het brandpunt: *"wat op jou wacht, en wat
er stuk is"*), maar de rij is niet korter geworden. Acht van de negen
bevestigingsplichtige werkwoorden hebben nog geen weg naar een knop; welke er een krijgen,
is zijn beslissing.

## Vier staande regels van 17-09, geregistreerd en niet gebouwd

- **o-466** — zelfverbeterend onderzoek: een lokaal model dat zelf pagina's bezoekt,
  ontdekt, bewaart, **echt test** en voorstelt. Eerst de Obsidian- en chatgeschiedenis
  doorzoekbaar maken.
- **o-467** — wat Nathan moet zien, hoort in de JARVIS-tab. Hij leest geen losse
  .md-bestanden tussen mappen.
- **o-468** — elke webinteractie wordt een herbruikbaar playbook: selectors, klikvolgorde,
  gemeten tijd per stap, en **nooit een vaste `sleep(n)`** waar een wachtconditie kan.
- **o-469** — Nathans eigen TikTok- en Instagram-favorieten als onderzoeksbron, plus een
  veilige aparte invoerweg voor wachtwoorden ("ghost chat").

~~Alle vier wachten op de toestemmingslaag van F9 voor er iets van gebouwd wordt.~~

**Bijgewerkt 26-09-2026:** o-466 en o-469 zijn wél begonnen, als nachtwerk dat alleen
leest en ordent — geen inloggen namens Nathan, niets kopen, niets installeren. Zie
[[Nachtklus lokale modellen]]: de vault-indeling en de TikTok-verwerking zijn allebei eerst
op een verse, met de hand ingedeelde set bewezen. o-467 kreeg een eigen pagina voor Nathan
(http://127.0.0.1:8391/, knoppen in plaats van .md-bestanden). o-468 (playbooks) staat nog open.

## De stand, 26-09-2026 — twee accounts en acht besluiten

- **Twee Claude-sessies om de beurt** (code en desktop), met een estafette-slot zodat ze
  nooit tegelijk in dezelfde repo werken.
- **Lokaal eerst:** achtergrondtaken gingen 7 van 7 naar het abonnement; nu gaan taken die
  niet bouwen naar het eigen snelle model — maar alleen als dat model zijn proef haalde.
  Het verzon eerst in 6 van 6 rapporten dat het bestanden had "gelezen"; de code weigert
  zo'n rapport nu.
- **Nathans regel voor keuzes (26-09):** *"snelheid eerst maar fix zoveel mogelijk de
  nadelen"*. Daarmee zijn acht open keuzes beslist, onder meer: het snelle model wijkt niet
  meer voor het zware, en een te vroeg afgekapte zin wordt samengevoegd met wat hij daarna
  zegt (zodat JARVIS sneller mag beslissen dat hij uitgesproken is: 5 hangende zinnen → 2).
- **Spraak:** Parakeet raadde bij 6 van Nathans 42 vragen Engels; een taalwacht stuurt die
  nu door Whisper met Nederlands vastgezet.
- **Handen:** de overgenomen knijpregel van barehands was in het verkeerde assenstelsel
  gerekend. Zie de les hieronder.

**Les van 26-09 die verder reikt:** *een overgenomen drempel is een getal in een
assenstelsel.* Jared stelde zijn knijpdrempels af op ruwe camera-coördinaten van een
1920×1080-camera; JARVIS rekende ze in schermpixels. Zijn eigen notities noemden het
bereik (2,1–5,5) al — dat was de controle die niemand deed. Zie ook [[Meten wat er echt gebeurt]].

## Vaste valkuilen

- **`.venv\Scripts\python.exe`**, nooit systeem-Python — die mist `onnxruntime` en
  `pygetwindow`, en dan falen controles **open** in plaats van dicht.
- **`git commit -- <paden>`**, nooit `git add -A`: de index is gedeeld met een draaiende
  lus.
- **Nooit `Stop-Process -Force`** op de Unreal-editor.
- **Schrijf code met een bestand, niet met een heredoc** — die vreet backslashes, en
  backticks in een shell-regel vreten je variabelenamen.
- **Zware metingen losgekoppeld draaien**, anders legt de achtergrondmaaier je eigen
  waarnemer om.

---

**Verwant:** [[Meten wat er echt gebeurt]] · [[Controletoren ECLIPSE]]
