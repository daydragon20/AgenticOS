---
bron: https://code.claude.com/docs/en/model-config
melding: https://www.tiktok.com/@expainingai/video/7708824523566550286 (bewering: standaard-effort verlaagd naar medium en zelf in te stellen)
aanvulling: https://platform.claude.com/docs/en/build-with-claude/effort ; https://www.claude.com/blog/claude-model-and-effort-level-in-claude-code
datum: 2026-12-03
thema: AI-agents (Claude Code), instelling effort voor bouwers en keurders
soort: officiële documentatie, bewering nagegaan
licentie: documentatie van Anthropic, alleen lezen
commercieel: niet van toepassing
tags: [el-cartel, bron]
---

# Claude Code: de standaard-effort is voor de nieuwste modellen medium, en zo zet je hem vast

## Wat het is
De bewering uit de TikTok klopt ten dele. Volgens de officiële pagina "Model configuration" (gelezen op 3 december 2026, de eerste ~100.000 tekens van 142.000):
- **Standaard (zonder instelling):** `medium` voor Fable 5.2, Opus 5.5, Sonnet 5.5 en Haiku 5.5; `xhigh` voor Opus 4.7; `high` voor de andere modellen in de tabel. Een organisatie kan een eigen standaard zetten voor haar standaardmodel.
- **"Verlaagd"** is de woordkeuze van de maker. De documentatie vergelijkt Opus 5.5 met Opus 5: Opus 5.5 begint op `medium`, een stap lager dan de `high` van Opus 5. Anthropic zegt dat Opus 5.5 op `medium` bij testen met code en kenniswerk gelijk is aan of beter dan Opus 5 op `high`. Dat is Anthropics eigen bewering; een logboekregel over "verlaagd" vond ik niet.
- **Zelf in te stellen, in deze volgorde (de eerste die geldt wint):** de omgevingsvariabele `CLAUDE_CODE_EFFORT_LEVEL`; een niveau in de sessie (`/effort`, de `/model`-kiezer); de startvlag `--effort <niveau>`; instellingen (`modelSettings` per model of de sleutel `effortLevel`); dan de modelstandaard. `/effort auto` wist een opgeslagen niveau. Een skill of subagent kan met `effort` in de kop een eigen niveau zetten.
- **De sleutel `effortLevel`** accepteert low, medium, high en xhigh; `max` niet. In de **gebruikersinstellingen negeert Claude Code een `effortLevel` op het hoogste niveau voor Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2 en nieuwer.** In project-, lokale en beheerde instellingen en bij `--settings` geldt hij wel.

## Waarom waardevol
Nathans werkregels zeggen: autonome agents draaien op effort xhigh. Wie dat alleen in de gebruikersinstellingen zet, krijgt voor de nieuwe modellen waarschijnlijk geen xhigh, maar de standaard medium, zonder foutmelding. Dat raakt elke bouwer, keurder en subagent die op die modellen draait.

## Hoe te gebruiken (een lat, nooit namaken)
- **Meten in plaats van geloven:** in een verse sessie `/effort` openen en lezen welk niveau er staat, op het model dat de bouwer echt gebruikt. Niets aannemen op grond van de instellingen.
- **Vastzetten waar het wél geldt:** de startvlag `--effort xhigh` in `start_builder.ps1`, de omgevingsvariabele `CLAUDE_CODE_EFFORT_LEVEL`, een project-instelling, of `effort` in de kop van een subagent. Lezen, tests en keuren op sonnet kan bewust lager (de regels zeggen dat zuinigheid in het model zit, niet in effort; Nathan beslist).
- Een schrijver van de brief moet in het logboek van de run noteren welk niveau er echt draaide.
- Dit is een voorstel. Ik heb niets aangepast aan Nathans instellingen of `start_builder.ps1`.
- De flxrnc-playbook (zie [[notities/2026-12-03 Remotion Skills en animatierepo-lijsten]]) zegt "High in plaats van Max"; dat is zijn voorkeur, geen meting van ons. Nathans eigen metingen en regels wegen zwaarder.

## Links
- Officiële pagina: https://code.claude.com/docs/en/model-config
- Effort in de API: https://platform.claude.com/docs/en/build-with-claude/effort
- Blog over model en effort in Claude Code: https://www.claude.com/blog/claude-model-and-effort-level-in-claude-code
- TikTok: https://www.tiktok.com/@expainingai/video/7708824523566550286

## Foto's
Geen.

## Onzeker
- De TikTok is niet geladen; ik ken zijn tekst niet. Alleen de bewering uit het verzoek is getoetst.
- Ik las de eerste 100.000 van 142.000 tekens van de pagina. Later op de pagina staat misschien nog iets over subagent-niveaus.
- De documentatie noemt xhigh niet bij subagent- of skill-koppen; dat veld is alleen als "effort" beschreven. Of een subagent een niveau van de ouder erft, is niet nagegaan.
- Nathans eigen `settings.json` en `start_builder.ps1` zijn niet gelezen. Of zijn bouwers dus echt op medium draaien, is niet vastgesteld.
- De zoekopbrengst noemt ook oudere berichten (Opus 4.6, versie 2.1.68) over een standaard van medium; dat zijn bronnen van derden en ik kon het niet in de officiële wijzigingenlijst bevestigen.
