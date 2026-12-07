---
bron: https://www.youtube.com/watch?v=R_e2ebz4Dgo
datum: 2026-12-03
bron-datum: 2026-09-23
thema: modelkeuze, kosten, blind vergelijken
soort: video + blogpost met prompts en cijfers + repo
licentie: video en blog standaard auteursrecht; repo per-simmons/simmonsbench-agent-fanout MIT
commercieel: ja voor de aanpak; de MIT-repo mag hergebruikt worden met licentievermelding
tags: [el-cartel, bron, youtube]
---

# Opus 5.5, Fable 5.1 en GPT-6 Astra: kosten en tijd bij dezelfde opdracht, blind gerangschikt

## Wat het is
Pat Simmons geeft drie modellen vier keer dezelfde opdracht: een winnende website klonen, een merkwebsite klonen, een RollerCoaster Tycoon-kloon in de browser en een schoen in Blender met een productpagina. De uitkomsten staan als kolom A, B en C naast elkaar en hij rangschikt ze voor hij weet welk model wat deed. Daarna meet hij kosten (API-gelijkwaardig; de runs zelf liepen op abonnementen) en tijd.

De uitkomst, uit de blogpost en gecontroleerd tegen het transcript:

| Opdracht | Rangorde | Opus 5.5 | Fable 5.1 | Astra |
|---|---|---|---|---|
| Awwwards-site klonen | Fable, Opus, Astra | 47 dollar, 76 min | 178 dollar, 75 min | 145 dollar, 60 min |
| Merkwebsite klonen | Opus, Fable, Astra | 59 dollar, 74 min | 107 dollar, 45 min | 33 dollar, 39 min |
| Schoen in Blender | Astra, Opus, Fable | 33 dollar, 91 min | 65 dollar, 68 min | 13 dollar, 43 min |
| RollerCoaster Tycoon | Opus, Astra, Fable | 85 dollar, 81 min | 53 dollar, 58 min | 6 dollar, 32 min |
| Totaal | | 224 dollar, 322 min | 403 dollar, 245 min | 197 dollar, 175 min |

Opus werd twee keer eerste, twee keer tweede en nooit laatste. Fable werd twee keer laatste. Astra won het 3D-werk en was in totaal het goedkoopst. De blogpost beschrijft ook een tweede ronde met dezelfde drie apps die niet in de video staat.

## Waarom waardevol
Het is een kant-en-klaar voorbeeld van wat Nathans regels vragen: dezelfde brief, een blinde rangschikking en kosten en tijd per model naast elkaar. Het laat ook zien dat "duurder per token" niet "duurder per klus" betekent. Opus gebruikte 570,9 miljoen invoertokens tegen 304,6 miljoen bij Fable en was toch goedkoper per klus. Het goedkoopste model (Astra) won het beeldwerk.

## Hoe te gebruiken (een lat, nooit namaken)
- Neem de opzet over als lat voor Nathans eigen modelkeuze: een vaste brief voor een EL CARTEL-onderdeel (bijvoorbeeld een haven met kranen), meerdere modellen, willekeurige volgorde, een keurder die niet weet welk model wat deed en een tabel met kosten, tijd en rang. Een bewust slechtere variant moet lager scoren.
- Meet in Nathans eigen telling: bij een abonnement is de kostprijs de weeklimiet en niet de API-prijs.
- De repo `simmonsbench-agent-fanout` start zes agents naast elkaar en verzamelt tokens, kosten en tijd. De blog noemt zes iTerm-vensters, dus het is voor Mac gemaakt. Gebruik het als leesvoorbeeld en bouw voor Windows zelf.

## Links
- Video: https://www.youtube.com/watch?v=R_e2ebz4Dgo
- Blogpost met prompts, uitkomsten en cijfers: https://www.aiformortals.co/blog/opus-5-5-vs-fable-5-1-vs-gpt-6-astra
- Repo (MIT): https://github.com/per-simmons/simmonsbench-agent-fanout
- Kloon-vaardigheid: https://github.com/per-simmons/clone-app-pat-pro-public (licentie niet gecontroleerd)

## Onzeker
- Eén uitvoering per opdracht, vier opdrachten, een enkele beoordelaar met eigen smaak en brieven van hemzelf. Dat is een indicatie en geen benchmark. Hij zegt zelf dat je het met een korreltje zout moet nemen.
- "Blind" is beperkt: bij de RollerCoaster-bouw zegt hij een model aan het kleurenpalet te herkennen.
- De prijs van Opus 5.5 (4 dollar invoer en 20 dollar uitvoer per miljoen tokens, "40 % goedkoper dan Opus 5") en de benchmarkcijfers komen van Anthropics aankondiging zoals de video die toont. Ze zijn niet nagerekend.
- In een grafiek in de video scoort Opus 5.5 bij agentisch programmeren op gemiddelde inspanning het best en op hoog en extra hoog slechter (bij een van de tests). Dat botst met Nathans regel om op xhigh te draaien. Dit is een bewering uit de video die ik niet heb nagekeken. Eigen proef: dezelfde brief op medium en op xhigh.
- Kosten zijn API-gelijkwaardig; wat hij echt betaalde ligt lager door de abonnementen.
