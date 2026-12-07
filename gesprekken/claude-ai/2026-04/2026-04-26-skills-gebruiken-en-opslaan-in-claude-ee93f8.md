---
bron: claude-ai
datum: 2026-04-26
titel: "Skills gebruiken en opslaan in Claude"
beurten: 14
id: ee93f850-6947-4a18-9eb1-0fb07c1f853c
tags: [gesprek, claude-ai]
samenvatting: "Wil dat Claude zijn skills automatisch gebruikt zonder telkens in de prompt"
---

# Skills gebruiken en opslaan in Claude

> Onderwerp: [[Onderwerp - Ai-en-agents]] — Wil dat Claude zijn skills automatisch gebruikt zonder telkens in de prompt

## Kern
- Nathan vroeg hoe skills werken en of hij ze elke keer in de prompt moet zetten.
- Claude: een skill is een SKILL.md met instructies. Ze geven geen nieuwe tools, alleen context. Claude gebruikt een skill automatisch als de beschrijving bij de taak past.
- Voor Claude Code: zet in CLAUDE.md dat Claude eerst alle skills in `.claude/skills/` bekijkt en de relevante kiest. Houd skills kort en specifiek.
- Idee van Nathan: alleen de titels van alle skills laden en daarna de interessante volledig lezen. Claude vond dat werkbaar; de beperking is vooral het onderhoud van de skills.

## Over Nathan
- Heeft een gstack-skill en een skill om video's te bewerken met Claude Code.

## Uitgewerkt
- Voorgestelde structuur:

```
.claude/
├── CLAUDE.md
└── skills/
    ├── video-editing.md
    ├── gstack.md
    └── website-automation.md
```

## Verwant
[[ai-automation-agency|AI Automation Agency]]
