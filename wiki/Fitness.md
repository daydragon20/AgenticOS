---
soort: entity
bijgewerkt: 2026-12-14
---
# Fitness

De gymroutine van Nathan: het vijfde deel van de HALO-app (de bol draaien: Nu · Leerstof · Herhalen · Examens · **Fitness**). Per oefening een bewegend anatomisch figuur, gewicht, herhalingen, set-vinkjes en een rusttimer.

## Waar wat staat
- **De app (bron):** `C:\Dev\GYMROUTINE\index.html`. Hij is één bestand; `tools/naar_leerstof.py` kopieert hem naar de HALO-app (`C:\Dev\LEERSTOF\fitness\`).
- **De gegevens (eigenaar):** LIFE_OS op de pc, `C:\Dev\LIFE_OS\data\gym\journaal.jsonl`. Het bestand wordt alleen aangevuld: elke wijziging op de gsm is een regel met een tijdstempel. De gsm stuurt ze via de tunnel van HALO (`/extern/gym`, met de sleutel) en haalt alles terug als de opslag van de gsm gewist is.
- **De notities (lezer):** na elke training maakt LIFE_OS per training en per week een notitie in `wiki/fitness/` van de kluis die Obsidian opent. Begin bij [[fitness-overzicht]]. JARVIS vindt ze via zijn vault-zoeker.

## Privé
`wiki/fitness/` staat in `.gitignore`: trainingsgegevens gaan niet naar de publieke GitHub-repo van deze kluis.

## Verwant
- [[Thuis TV]]: dezelfde bol en remote zitten in HALO.
