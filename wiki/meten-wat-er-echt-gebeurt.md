# Meten wat er echt gebeurt

Een verzameling harde lessen uit het bouwen van [[JARVIS Bouwbijbel]], allemaal betaald
met een halve dag zoeken in de verkeerde laag. Ze gaan niet over JARVIS; ze gaan over
meten.

---

## 1. Een tijdlimiet leest als traagheid

JARVIS deed er 42,9 seconden over per gespreksbeurt. Dat leest als *"het model is traag"*
of *"de kaart is bezet"*, en het was geen van beide: er stond een timeout van 40 seconden
in de sessielaag. Zwijgt een motor 40 s, dan wordt hij weggegooid en schuift het door naar
de volgende — die wél antwoordt.

**De verdeling verraadt het, niet het gemiddelde.** Over 284 beurten:

```
  0 sneller dan 40 s
  0 tussen 20 en 40 s
gaten in banden: 216x 1 limiet, 49x 2, 18x 3, 1x 4
```

Traagheid geeft een staart onder de grens. Een tijdlimiet geeft een **harde bodem en
veelvouden**. Deel elk gat door de kandidaat-limiet en kijk of er banden ontstaan — één
regel code, en het vervangt een dag zoeken.

**De oorzaak was een naam die nergens op uitkwam.** De motorvoorkeur stond op
`groq_derde`, en die stond niet in de tabel met bouwers. Een `else` ving dat stil op en
zette de langzaamste motor vooraan. Een naam zonder bestemming, opgevangen door een
vangregel, kostte 40 seconden per beurt.

## 2. Nul is een geloofwaardig antwoord, en dat maakt het gevaarlijk

Een script las `poort.NIVEAUS` in plaats van `poort.WERKWOORDEN` en meldde *"0
bevestigingsplichtige werkwoorden"*. `NIVEAUS` bestond — het was alleen een heel andere
tabel. Geen fout, geen waarschuwing, gewoon nul.

Dezelfde dag, twee keer nog: een teller die `== 9 momenten` eiste waar er zeven verplicht
waren, gaf altijd nul. En een document dat 468 opdrachten belóófde toonde er 442, omdat de
lus alleen over acht bekende categorieën liep en de rest stil oversloeg.

**Regel:** een meter die nul meldt, moet je kunnen laten zakken én slagen op dezelfde
gegevens. Kan hij alleen maar nul, dan meet hij niets.

## 3. Een tegenproef dekt alleen wat je hébt bedacht

Dit is de duurste les van 17-09, en hij gaat tegen de vorige in.

Een meter meldde **69 kapotte verwijzingen** in een documentenmap. Hij had **twee**
tegenproeven, allebei groen. Het getal was onzin: de regex had `json` vóór `jsonl`
staan, en een alternatie in Python is geordend en niet gulzig — dus `poort_log.jsonl`
werd afgeknipt tot `poort_log.json`, een pad dat inderdaad niet bestaat. **De meter meldde
zijn eigen knipwerk.** Het echte getal was 21.

Waarom de tegenproeven hem niet vingen: de tweede ging over URL's, want dat was de
valse-positievenklasse die ik **al kende**. Je bedenkt tegenproeven voor de fouten die je
je kunt voorstellen.

Het kwam pas uit toen ik de **reparatie ging uitvoeren**. Een zoek-en-vervang over alle
documenten raakte er precies één — en dat was het document waarin de voorbeelden
stonden.

> **De reparatie uitvoeren is de proef die de rest vindt.**

Dus: bouw de tegenproef, maar geloof een bevinding pas als je hem hebt proberen te
repareren. Raakt de reparatie minder dan de bevinding belooft, dan is **de bevinding**
verdacht, niet de reparatie.

## 4. Een tegenproef hoort bij elke nieuwe meter

Niet *"de proef slaagde"*, maar *"hier is het geval waarin hij aantoonbaar zakt"*. De
sterkste vorm: draai de **oude** code op dezelfde gegevens en eis dat het verschil
zichtbaar wordt.

```
oude lus  ->  26 opdrachten kwijt   (zo hoort het, anders meet de proef niets)
nieuwe lus ->  0 kwijt
```

Zakt de tegenproef niet, dan stopt de proef met "NIET GEMETEN" in plaats van groen te
melden. Dat is een **derde uitkomst** naast goed en fout, en zonder die derde lees je een
blokkade als een uitslag.

## 5. Code op schijf is geen code die draait

Een reparatie committen en dan meten, meet het verleden. De draaiende dienst had de
wijziging nog niet gezien; de meting was 5 minuten na de commit en 2 uur na de laatste
herstart. Zet in elke proef die met een levende dienst praat een controle: *draait deze
dienst de code die op schijf staat?* — met de bestandsnaam erbij, want "iets is oud" zegt
niet wat je moet herstarten.

## 6. Schat geen tokens, tel ze

Zes prompts geschat op ~4 tekens per token. Alle zes zaten er meer dan 40 tokens naast, en
alle zes te laag — 25 tot 50 %. Op een grens van 400 was dat het verschil tussen twee
overschrijdingen en vier. De tokenizer stond al die tijd op dezelfde server.

## 7. Twee metingen tegelijk meten elkaar

Twee meetruns door elkaar gaven 38 rijen waar er 20 hoorden te staan, en een getal dat
47 % te hoog was. Een leeg uitvoerbestand (Python bufferde) las als "hij is doodgegaan", en
er ging een tweede achteraan.

**Bouw het slot, niet de discipline.** En tel bij het tellen van je eigen processen: een
venv-starter en zijn kind zijn **één** meting, en een zoekopdracht naar je eigen scriptnaam
vindt de zoekopdracht zelf.

---

**Verwant:** [[JARVIS Bouwbijbel]] · [[Controletoren ECLIPSE]] · [[Discipline Systemen]]

## 8. Een getal uit een ouder verslag is een bewering, geen meting

Op 21-09-2026 moest ik in [[JARVIS Bouwbijbel]] twee keer op één dag een eigen bevinding
intrekken, allebei met dezelfde vorm: een getal uit een ouder verslag overgenomen als
vergelijkingspunt, zonder te meten *wat er toen geteld werd*.

De scherpste: ik meldde dat de systeemprompt **+74 %** was gegroeid, met een alarmerende
post erbij — *"~4.450 tokens onverklaard"*. Gemeten bleek het oude getal (6.987) niet de
systeemprompt te zijn maar **één onderdeel** ervan, dat veertien versies lang geen token
veranderde. Het "gat" waren precies de drie stukken ernaast. Echte groei: **+102 tokens**;
per verzoek zelfs **−2 %**.

Het verraderlijke is dat er niets kapot gaat. De getallen zijn echt, de rekensom klopt,
het verhaal is plausibel — dus komt er geen foutmelding. Een verkeerde noemer voelt als
een meting.

> **Regel:** vergelijk je een nieuw getal met een oud, meet dan eerst het oude opnieuw met
> hetzelfde gereedschap. Kan dat niet, reconstrueer dan de toestand van toen. Een verschil
> van meer dan een factor twee tussen twee metingen van "hetzelfde" is bijna altijd twee
> verschillende dingen, geen verandering. En een bevinding met een alarm dat je zelf niet
> kunt verklaren, is eerst naar binnen toe verdacht.

## 9. "Intermitterend" is vaak een schakelaar die je niet ziet

Een tegenproef in JARVIS zakte *"ongeveer een op de zeven keer"*, en dat stond drie
keuringen lang als **oorzaak niet vastgesteld**. Twee mensen probeerden het na te doen en
kregen 6 van 6 en 0 van 24 goed — dus het leek weg.

Het was er nooit weg. De faalgevallen traden op wanneer een bepaalde poort **bezet** was,
en de geslaagde runs liepen allemaal terwijl die poort stil lag. Met een stub die de
conditie afdwingt: **7 van 7 fout**, tegen **0 van 7** met een vrije poort. De "kans van 1
op 7" was niets anders dan de kans dat een ander proces toevallig draaide.

> **Regel:** boek een verschijnsel pas als toeval wanneer je de omstandigheden hebt
> gevarieerd en het toch wisselt. Zolang je alleen hebt *herhaald*, meet je hoe vaak de
> omgeving toevallig meewerkt. En zet de conditie zélf aan: een stub is meestal goedkoper
> dan het echte ding — hier 17 GB VRAM bespaard door één poort bezet te houden.

## 10. De meetplek kan het antwoord bepalen

Vier keer achter elkaar nul gebeurtenissen bij een invoermeting, met vier verschillende
opstellingen. Geen van de verklaringen klopte (thread, window station, vergrendeld scherm,
muisversnelling). De beslissende meting was de teller die zulke sloten zelf gebruiken:
**8.640,9 → 8.641,6 s** over drie prikkels — precies de verstreken tijd, dus er kwam
niets aan. Muis, toetsenbord en `SetCursorPos` verzetten samen **nul pixels**.

Het gevolg reikt verder dan die ene meting: een aanval die vanaf zo'n plek *niet lukt*, is
geen bewijs dat het slot dicht is. Onmeetbaar is niet veilig.

> **Regel:** als een meting nul geeft, toets eerst of het meetpad zelf werkt — met een
> prikkel waarvan je weet dat hij moet aankomen. Zie ook [[Meten wat er echt gebeurt]] §2.
