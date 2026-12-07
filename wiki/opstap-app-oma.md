# Op Stap — de uitstap-app voor oma

Een app met één knop voor **Hilde Theys**, Nathans oma en bestuurslid bij
**Neos Schilde/'s-Gravenwezel**. Ze spreekt op haar iPad het verhaal van een
daguitstap in, en er komt een net PDF-programma uit dat ze kan afdrukken of
doormailen.

Gebouwd op 28 augustus 2026. Code: `C:\Dev\opstap`.
Live: <https://neos-uitstap.vercel.app>

## Het probleem dat het oplost

Oma had één Word-sjabloon dat ze telkens overschreef. Het bestand heet nog
altijd *"Daguitstap naar Texture museum en Libeco.docx"* terwijl er een
programma voor het Gallo-Romeins Museum in staat. Alle informatie zat in haar
hoofd of op een briefje; het structureren was het werk.

De app draait dat om: **zij vertelt, de machine structureert.**

## Hoe het werkt

1. Eén grote knop → één groot tekstvak.
2. Ze dicteert met het microfoontje van haar toetsenbord. Rommelig en door
   elkaar mag: "wacht, ik vergat het adres" wordt gewoon verwerkt.
3. Terwijl ze praat vinkt de app live af wat er al verteld is — acht rubrieken,
   van *waar gaan we naartoe* tot *telefoonnummer*. Dat gebeurt lokaal in de
   browser, zonder netwerkoproep.
4. Een taalmodel zet het om naar een gestructureerd programma.
5. Ze kijkt het na en drukt op **Maak het blad**.

## Beslissingen die de moeite waard zijn

**De app valt nooit stil.** Naast het taalmodel zit er een volledige
regelparser in die geen AI nodig heeft. Zonder API-sleutel, bij een storing, of
bij een onbruikbaar antwoord neemt die het over. Oma krijgt altijd een blad.

**Gesproken uren waren het echte werk.** Wie een uitstap vertelt zegt
*"half acht"* en *"kwart voor tien"*, niet *"07:30"*. De eerste versie van de
parser vond nul programmaregels in een echt verhaal. Er zit nu een Vlaamse
tijdherkenning in, plus een chronologische correctie: *"om zeven uur zijn we
terug"* wordt 19:00, omdat een dagverhaal in volgorde verteld wordt.

**Geen database, geen inlog.** Alles staat in `localStorage` op haar iPad. Zo
staat er geen telefoonnummer van een lid op een vreemde server.

**Spraak zit in de app zelf — op twee manieren.** Wispr Flow valt niet aan te
sturen: het is een toetsenbord, en een webpagina mag niet aan het toetsenbord
van het toestel komen. In een Safari-tabblad gebruikt de knop Safari's eigen
spraakherkenning. Maar **in de app op het beginscherm weigert iOS die
herkenning** ("geen toestemming", wat je ook instelt) — ontdekt op 21-09-2026,
terwijl oma er live mee bezig was. Daar neemt de knop nu zelf op met de
microfoon (dat mag wél), knipt de opname bij elke korte stilte in stukken van
15 tot 55 seconden, en laat Whisper bij Groq elk stuk uitschrijven via
`/api/spraak`. Gratis, met dezelfde Groq-sleutel. De stukken blijven onder de
4,5 MB die Vercel toelaat.

**Het beginscherm-icoon heeft zijn eigen opslag.** Safari en de app op het
beginscherm delen géén `localStorage`. Opent oma de link in Safari, dan ziet ze
haar documenten niet — ze zijn niet weg, ze staan in de andere bak. Het icoon
weghalen is wél gevaarlijk: dan kan die opslag mee verdwijnen. En omdat er geen
service worker is, onderbreekt een nieuwe deploy haar nooit: de open app
draait gewoon de oude versie tot ze opnieuw opent.

**Het verhaal wordt woord voor woord bewaard** (sinds 21-09-2026). Voordien
stond wat ze vertelde alleen in het geheugen van de pagina; sloot iOS de app,
dan was het weg. Nu staat het als klad in `localStorage` tot er een programma
van gemaakt is, en toont het beginscherm "Verder met mijn verhaal".

**Elke uitstap onthoudt haar verhaal** (21-09-2026, na een test met oma).
Oma wilde dagen later "max 2 consumpties" toevoegen, maar het verhaal was weg.
Nu bewaart elke uitstap haar brontekst, en opnieuw maken werkt dezelfde uitstap
bij in plaats van een tweede aan te maken. Dat laatste had een verborgen
gevaar: bij een drukke Groq valt de app terug op een ruwe versie zonder AI, en
die zou nu het goede blad overschrijven. Daarom mag een noodversie nooit een
bestaand blad vervangen, en kan de vorige versie teruggezet worden.

**Werken via Dispatch.** Dispatch kon geen taak starten in deze map zolang er
een sessie liep. Afspraak: Dispatch stuurt berichten naar die sessie in plaats
van een nieuwe te starten.

**Doorsturen kan niet met `mailto:`.** Die link kan geen bijlage meenemen; dat
staat niet in de standaard. Het deelvenster van iOS wél: daar kiest ze Outlook
en het blad zit als bijlage in een nieuw bericht.

**Het merk.** Eerst een eigen merkteken (een weg naar de horizon), op vraag van
Nathan vervangen door een grote rode N in Neos-rood `#D0271D`. Eigen ontwerp,
geen kopie van het officiële Neos-logo — dit is een privé-gereedschap, geen
product van Neos.

## Stand

De Groq-sleutel staat sinds 28-08 in Vercel (`GROQ_API_KEY`), voor alle drie
de omgevingen — voor de slimme omzetting én sinds 21-09 voor de spraak.

## Wat het over bouwen leerde

Twee stille fouten kostten de meeste tijd, allebei omdat het *gereedschap* loog
in plaats van de code. Een heredoc at een backslash-niveau op, waardoor een
regex stil kapot ging zonder één foutmelding. En een oude server bleef een poort
vasthouden, zodat twee metingen op een verouderde build sloegen — en ik een
conclusie moest terugdraaien die ik al getrokken had.

Beide keren was de les dezelfde: **controleer je meetlat voor je de code
verbouwt.** Zie ook [[discipline-systemen]].

Verwant: [[nathans-levensplan]] · [[controletoren-eclipse]]
