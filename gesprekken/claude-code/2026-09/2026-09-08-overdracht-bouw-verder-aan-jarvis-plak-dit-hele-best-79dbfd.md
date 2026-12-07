---
bron: claude-code
datum: 2026-09-08
titel: "# Overdracht: bouw verder aan JARVIS *Plak dit hele bestand als eerste"
beurten: 112
id: 79dbfdcf
project: C--Dev-JARVIS
tags: [gesprek, claude-code]
samenvatting: "Lange overdracht: verder bouwen aan JARVIS, 112 beurten werk met beslissingen en stand"
---

# Overdracht: verder bouwen aan JARVIS

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Lange overdracht: verder bouwen aan JARVIS, 112 beurten werk met beslissingen en stand

## Kern
- Een overdrachtsdocument voor een nieuwe Claude Code-sessie in C:\Dev\JARVIS: wie Nathan is, de projectregels, de architectuur, de valkuilen, de stand en wat nog moet.
- De enige waarheid over de stand is OPDRACHTEN.md; eerste handeling altijd `python Tools/opdrachten.py --open`, dan één ding pakken. Het ijkpunt is 00_opdracht/WAT_NATHAN_WIL.md.
- Nathan voegde toe: er ontbreken nog veel opdrachten die uit zijn oude JARVIS-chats gehaald moeten worden (telefoon, YouTube-systeem en alles eromheen). Pas daarna bouwen, niet stoppen tot het klaar is, met bewijs en een controle door een criticus-agent (bijvoorbeeld uit skills.sh).
- Claude zette Nathans punten eerst op de lijst, vond de chatlogs (brein/gesprekken en de huidige sessies onder fable-config), liet een ploeg van 13 lezers de brokken uitkammen en begon met het Groq-probleem. Daarna sessielimiet; de uitkamplooptaak kwam leeg terug (niets gevonden, niets gemist).

## Over Nathan
- 15 jaar, bouwt alleen, spreekt Nederlands. Denkt zeer snel en breed; zijn werkgeheugen is de flessenhals.
- Werkt het best met één stap tegelijk, alles op papier, bestanden die de agent zelf aanmaakt, warm en direct, geen opgeklopte voortgang.
- Zijn kwaliteitsnorm (7 sept 2026): "niet snel snel maar op de beste kwaliteit mogelijk en echt menselijk".
- Wil nooit meer dat iets wat hij vroeg in de chat verloren gaat: alles wat hij vraagt komt met zijn letterlijke woorden in de lijst.

## Uitgewerkt
**Vijf projectregels**
1. Meten, niet gokken (gemeten getallen met datum in commentaar).
2. Verzin nooit een bron.
3. Wat gevraagd is, gaat op de lijst, met citaat.
4. Alleen Nathan zet iets op af; de agent stelt `gemeten_af` voor.
5. Elke modus moet gedrag veranderen, niet alleen een kleur.

**Architectuur**
- Spraak in (oren.py) naar gezicht.py (webserver, poort 8378, SSE) met gezicht/index.html als dashboard.
- denker.py is de voorgrond (praten, antwoordt in seconden); werker.py de achtergrond (bouwen via claude.exe, mag minuten duren); motor.py kiest de motor en meldt wissels hardop.
- Rolverdeling (8 sept): praten en denken via Groq gpt-oss-120b (gratis), reserve Groq 20b, dan Fable, Astra, abonnement achteraan. Bouwen via het abonnement; Fable en Astra alleen als nood-fallback via poort_werker.py.
- Overige bestanden: groq_llm.py, poort_llm.py, modes.py (vijf modi), opdrachten.py. Testknoppen: TEST_MODES (27 controles), TEST_MOTOR (23), TEST_WERKER (20), TEST_GROQ, TEST_POORT, DIAGNOSE_GROQ.

**Valkuilen waar al voor betaald is**
- Cloudflare 1010 bij Groq door de standaard urllib-naam; eigen naam lost het op.
- gpt-oss is een redeneermodel: budget kan opgaan aan denken; reasoning_effort volgt de modus, reasoning_format staat op hidden.
- Gateway mag velden weigeren (stream_options, reasoning_effort, reasoning_format): veld laten vallen en opnieuw proberen.
- Hardgecodeerde paden: afleiden uit `__file__`; in werker.py (TAKEN) en motorkeuze.py (KEUZES) nog openstaand.
- Spraakcommando's met woordgrenzen (regex), motorwissel melden vóór de poging, stderr uitlezen.

**Af en gemeten:** modi-systeem (27/27), Experiential-poort, motorterugval (23/23), nood-fallback bouwen (20/20), Cloudflare-blokkade, redeneerbudget aan modus, TTWO en SPCX in de portefeuille.

**Wacht op Nathan:** Gmail versturen (OAuth-client), Outlook (Azure-app), webcam kopen, regelconflict r-0021 tegen r-0040. Grootste open stuk: het fundament van Jared Rhod (memory vault, backtalk, ai-visualizer, barehands) installeren en daar alles van JARVIS bovenop zetten, als gesprek met Nathan erbij.

**Zes anti-eisen:** geen film-UI zonder inhoud; geen oude versies oppoetsen; geen abonnement per zin; geen claude.ai-artifacts (alles lokaal op 127.0.0.1); geen tweede AgenticOS dat handmatig onderhoud vraagt; geen scope-explosie zonder werkende kern.

**Afblijven:** eclipse_dashboard.py en de draaiende lus van ECLIPSE_GDD. De minimap rond de bol hoort bij de game, niet bij JARVIS.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]] [[controletoren-eclipse|Controletoren ECLIPSE]] [[Nathan - wie ik ben]]
