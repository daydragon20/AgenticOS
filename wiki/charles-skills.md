---
bron: https://github.com/LemonFace0309/charles-skills
bewaard: 2026-11-08
---

# Charles-skills (ontwerpkwaliteit voor agents)

Een verzameling `SKILL.md`-skills van Charles Liu, de maker van de reeks "Removing AI Slop". Ze werken voor Claude Code en Codex. Voor Nathan tellen er drie: samen vormen ze een maatstaf om een scherm van "het werkt" naar "Apple-kwaliteit" te krijgen. Kopie in de kluis: `skills/charles-skills/` (unslop, polish, unreasonable-craft, met BRON.txt).

| Skill | Waarvoor | Wanneer |
| --- | --- | --- |
| **charles-unslop** | Een scherm dat er AI-gemaakt uitziet ontwerpen rond één echt idee | Paarse verlopen, gloed, glas, emoji-iconen, pil-badges, drie gelijke kaarten, hoofdletters met spatiëring |
| **charles-polish** | Een werkend scherm stap voor stap beter maken, met beweging die frame per frame klopt | "Voelt niet af", knoppen, focus, easing, overgangen |
| **charles-unreasonable-craft** | De lat op Awwwards of een Apple Design Award leggen | Alleen voor grote ontwerprondes, niet voor kleine fixes |

De andere drie (arcade-motion, claude-editing, storage-cleanup) zijn voor zijn eigen video- en Mac-werk en zijn hier niet bewaard.

## Kern van unslop
- **Volgorde:** eerst renderen en de tekens nalopen, dan een richting kiezen, dan **schrappen**, en pas daarna de passes doen: spacing, kleur, iconen, tekst, letters, layout, details, het moment, beweging.
- **Richting in vijf regels:** het product, het karakter (verboden woorden: clean, modern, sleek, minimal, premium), de wereld waar het bij hoort, het ene rijke moment en één eigen signatuur.
- **Schrappen:** vraag bij elk element "wat breekt er als dit weg is?" Geen antwoord betekent weg.
- **Kleur:** één accent in de chrome. Schermen waar je lang naar kijkt houden neutrale vlakken; kleur hoort in de inhoud.
- **Beweging:** standaard weg. Alleen beweging die iets uitlegt blijft.
- **Eindtoets:** zet de naam van een ander product erop. Past het scherm nog, dan is het nog te algemeen.

## Kern van polish
- **Score 3 tot 10:** 7 betekent elke toestand ontworpen, 8 betekent één ding dat mensen screenshotten. Geef je eigen werk nooit 10.
- **Details:** tabular-nums, raakvlak van minstens 44 px, indrukken met scale(0.96), hover alleen op toestellen met `(hover: hover)`, geen layoutsprongen, kleurcontrast van minstens 4,5:1.
- **Beweging:**
  - Een vinger volgen gebeurt direct, zonder easing.
  - Iets dat onderbroken kan worden, krijgt een veer.
  - Binnenkomen gaat ease-out, rond 200-300 ms; weggaan 20-30 % sneller.
  - Begin bij scale(0.95) en nooit bij 0.
  - Animeer alleen transform en opacity, en volg prefers-reduced-motion.
- **Controle:** frame per frame. Kijk naar het eerste frame, het laatste frame, flitsen en omkeren.

## Gebruikt voor
- [[HALO]]: de ontwerpronde van 08-11 (de bol, het menu, het blad "wat nu", de pc- en gsm-variant).

## Installeren in Claude Code
`npx skills add LemonFace0309/charles-skills --skill charles-unslop` (met `-g` voor alle projecten), of kopieer de map naar de skills-map.
