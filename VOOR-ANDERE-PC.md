# Opdracht voor de AI op de altijd-aan pc

Nathan vraagt je deze stappen uit te voeren en kort te melden wat lukte en wat niet.

## 1. Kijk na of alles binnen is
De vault staat in `C:\Users\natha\OneDrive\AgenticOS-vault`. Het vertrekpunt is `DOAC-Brein\00 Start.md` en daarna `DOAC-Brein\Mijn leven\Mijn leven.md`.
Wacht tot OneDrive klaar is met synchroniseren. Tel daarna in `DOAC-Brein`. Je zou ongeveer dit moeten vinden:
- `Principes`: 2.386
- `Subonderwerpen`: 1.200
- `Onderwerpen`: 180
- `Mijn leven`: 57, plus `Bruggen`: ongeveer 427
- `Afleveringen`: 639, waarvan 550 samengevat

## 2. Installeer het Jarvis-brein
- Volg `C:\Users\natha\OneDrive\Dev\JARVIS-BREIN\LEESMIJ.md` en draai `installeer-brein.ps1` in die map.
- Zet in `brein.json` `"prive_naar_groq": true`. Alles mag via Groq, ook privé.
- Controleer daarna twee dingen: `logs\start-brein.log` moet "brein gezond" tonen, en http://127.0.0.1:8790/gezond moet antwoorden.
- Zet de koppelcode uit `KOPPEL-JARVIS.txt` NIET in de chat. Zeg alleen dat ze klaar staat.

## 3. Maak de vault compleet
Er zijn bronnen, tips en referenties die jij of de sessie "Regiekamer" vond en die nog niet in de vault staan. Het gaat over agent-workflows, agents bouwen en besturen, VFX, animatie, content en El Cartel.
- Schrijf ze naar `wiki\Bronnen\<onderwerp>\`, één notitie per bron.
- Elke notitie bevat: titel, link, wat het is, waarvoor het bruikbaar is, en tags.
- Hergebruik bestaande notities en maak geen dubbels.

## 4. Afblijven
- Schrijf NIETS in `DOAC-Brein\`. Die map wordt gegenereerd en bij elke sync volledig overschreven.
- Eigen aanvullingen gaan naar `wiki\` of `AI-notities\`.
- Geheimen nooit in chat, logs of git.

## 5. Verslag
Hoogstens 10 regels: de tellingen, wat geïnstalleerd is, hoeveel bronnen erbij kwamen, en wat niet lukte.

---
## Achtergrond, als je meer wil weten
- **Hoe het DOAC-brein gemaakt is:** de scripts staan op de andere pc in `C:\Dev\doac-bron\scripts`. `build_vault.py` maakt de basis. `render_tree.py` maakt de lagen thema → onderwerp → sub → principe. `link_life.py` maakt de bruggen. `sync_vault.ps1` doet alles samen.
- **De data** staat daar ook, in `C:\Dev\doac-bron\data`, met `extract\*.json` per aflevering.
- **De lagen:** Mijn leven → thema → onderwerp → subonderwerp → principe → gast → aflevering → tijdstip. Elke notitie heeft ↑ ouders, ↓ kinderen en ↔ verwant.
