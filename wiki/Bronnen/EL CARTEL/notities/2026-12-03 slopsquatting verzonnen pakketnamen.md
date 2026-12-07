---
bron: https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen
melding: https://www.tiktok.com/@remonbiz/video/7704973855785340173
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: veiligheid (risico van agents die pakketten installeren) + tegenmaatregelen
licentie: paper op arXiv CC BY-NC-SA 4.0 (alleen lezen en citeren); npm-, pnpm- en Claude Code-docs geen open licentie
commercieel: n.v.t. (kennis, geen code)
tags: [el-cartel, bron]
---

## Wat het is
Een "slopsquatting"-aanval werkt zo. Een taalmodel verzint een pakketnaam die niet bestaat. Een aanvaller registreert die naam vooraf op npm of PyPI met kwaadaardige code. Een agent of mens die het advies volgt, installeert dan de aanval. De TikTok legt het juist uit. De echte bron is de USENIX Security 2025-paper van Spracklen e.a. ("We Have a Package for You!", Distinguished Paper).

De cijfers uit de paper:
- 16 codemodellen en 576.000 codevoorbeelden in Python en JavaScript. Commerciële modellen verzonnen gemiddeld 5,2 % van de pakketten, open modellen 21,7 %. GPT-4 Turbo deed het het best (3,59 %). Samen gaf dat 205.474 verschillende verzonnen namen.
- **Het gevaar zit in de herhaling.** Bij tien keer dezelfde prompt kwam 43 % van de verzonnen namen elke keer terug. Een aanvaller kan ze dus voorspellen en vooraf claimen. Een hogere temperatuur gaf meer verzinsels.
- Wat hielp (gemeten op DeepSeek): RAG, zelfcontrole en fine-tuning samen brachten het van 16 % naar 2,4 %. Fine-tuning alleen halveerde wel de codekwaliteit.

**Een echt geval dat Nathans werkwijze raakt** (Aikido, januari 2026). De verzonnen naam `react-codeshift` (een mengsel van `jscodeshift` en `react-codemod`) stond in een commit van 47 door een LLM geschreven Agent Skills. Via forks verspreidde hij zich naar 237 repo's. Een onderzoeker registreerde de naam zelf, onschuldig. Daarna kwamen er nog elke dag downloads binnen, volgens Aikido van agents die de `npx`-regel in een skill volgden. Er zat geen kwaadaardige code in, omdat hij er net eerst bij was.

## Waarom waardevol voor EL CARTEL
EL CARTEL wordt gebouwd door agents met "alles behalve betalen": ze mogen zonder vragen installeren. Three.js-projecten trekken veel npm-pakketten binnen, en Nathan haalt ook skillpakketten van anderen binnen (zie [[notities/2026-12-03 Scenario skills Blender- en Unreal-experts]], [[notities/2026-12-03 threejs-game-skills]]). Eén verzonnen naam in een agentbeurt of in een SKILL.md kan een installatiescript op zijn pc laten draaien, met toegang tot `.env`-sleutels. Nathans regel "een nooit-regel hoort in een hook of deny-lijst" past hier precies.

## Hoe te gebruiken (een lat, nooit namaken)
Tegenmaatregelen van zwak naar sterk, elk met de officiële bron. Het zijn voorstellen. Wijzigingen in instellingen en hooks blijven Nathans beslissing.
1. **Lockfile vast en `npm ci` in bouwruns.** `npm ci` vraagt een lockfile, stopt met een fout als die niet bij `package.json` past, en schrijft nooit iets naar `package.json` of de lockfile. Een agent die "even" een pakket toevoegt, valt dan op in de diff.
2. **Leeftijdsgrens op versies.** In npm 11.10+ zet `min-release-age` (in dagen, standaard uit) een minimumleeftijd: alleen versies die al zoveel dagen bestaan, worden geïnstalleerd. pnpm heeft `minimumReleaseAge` (in minuten; vanaf pnpm 11 staat het standaard op 1440, dus één dag). Dit vangt verse registraties, maar geen naam die een aanvaller lang vooraf claimde.
3. **Geen installatiescripts.** `ignore-scripts=true` in `.npmrc`. Bij een kwaadaardig pakket is het installatiescript de gebruikelijke weg om meteen code te draaien. Let op: sommige pakketten hebben een build-script nodig. Test dat eerst.
4. **Installeren is een poort in Claude Code.** Zet een `ask`-regel (of `deny` in onbewaakte runs) op `Bash(npm install *)`, `Bash(npm i *)`, `Bash(npx *)`, `Bash(pnpm add *)` en `Bash(pip install *)`. Deny- en ask-regels gelden ook voor deelcommando's in `&&`-ketens en subshells. Maar de docs zeggen zelf dat een regel niet elke variant van een commando vangt. Een PreToolUse-hook is sterker. Die controleert voor de install elke nieuwe naam in de registry: bestaat het pakket, hoe oud is het, wie publiceerde het, en is er een repo-link? Een onbekende of verse naam wordt geweigerd, met een logregel. Downloadtellers zijn geen bewijs (Aikido).
5. **Skills van anderen lezen voor je ze installeert.** Zoek in de SKILL.md's en scripts naar `npx`, `npm i` en `pip install`, en controleer elke genoemde naam in de registry.
6. **Proef met mutant** (zoals Nathans regels vragen): laat in een testrun een agent een bekende verzonnen naam installeren (bijvoorbeeld een naam die zeker niet bestaat). De poort moet weigeren. Een echte naam moet doorgaan.

## Links
- Paper (USENIX): https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen
- Paper (arXiv, volledige tekst): https://arxiv.org/abs/2406.10279
- Aikido over react-codeshift: https://aikido.dev/blog/slopsquatting-ai-package-hallucination-attacks
- npm-config (`min-release-age`, `ignore-scripts`, `allow-git`): https://docs.npmjs.com/cli/v11/using-npm/config
- `npm ci`: https://docs.npmjs.com/cli/v11/commands/npm-ci
- pnpm-instellingen (`minimumReleaseAge`): https://pnpm.io/settings
- Claude Code-permissies (regels, wildcards, grenzen, hooks): https://code.claude.com/docs/en/permissions
- Uitleg: https://socket.dev/glossary/slopsquatting
- Melding: https://www.tiktok.com/@remonbiz/video/7704973855785340173
- Verwant: [[notities/2026-12-03 Claude Security plugin]], [[notities/2026-12-03 claude-code-setup automatisering-advies]]

## Foto's
![[kijkers/beelden/tt-7704973855785340173-1.jpg]]

## Onzeker
- De modellen in de paper zijn oud (2024). Socket noemt 4,6 tot 6,1 % verzonnen namen in tests uit 2026, maar die bron heb ik niet zelf nagekeken. Hoe vaak Claude-modellen van nu dit doen, is niet gemeten.
- Volgens een LinkedIn-reactie kwamen de meeste namen uit vragen als "welk pakket moet ik installeren". In gewone agentcode is het aandeel waarschijnlijk lager dan de paper laat zien.
- Of agents echt een kwaadaardige slopsquat-naam installeerden, vond ik niet bevestigd. Bij react-codeshift is de toeschrijving van de downloads aan agents de lezing van Aikido. Aikido verkoopt ook een tool die installs controleert (SafeChain), dus het heeft er belang bij.
- De officiële npm-docs bevestigen `min-release-age`. Dat het in versie 11.10 kwam, en dat pnpm 11 standaard 1440 gebruikt, haal ik uit blogs.
- Of Nathans agents op Windows via de PowerShell-tool installeren, en of Bash-regels dat dan dekken, heb ik niet gecontroleerd. Een hook moet beide afdekken.
- De TikTok zelf heb ik niet bekeken, alleen het screenshot.
