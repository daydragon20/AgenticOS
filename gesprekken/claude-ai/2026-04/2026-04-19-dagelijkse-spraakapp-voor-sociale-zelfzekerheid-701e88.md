---
bron: claude-ai
datum: 2026-04-19
titel: "Dagelijkse spraakapp voor sociale zelfzekerheid"
beurten: 12
id: 701e886e-93a8-4a20-9947-b3787cf2ded8
tags: [gesprek, claude-ai]
samenvatting: "Appidee voor dagelijkse spraakoefening sociale zelfzekerheid, beter dan Elsa Speak"
---

# Dagelijkse spraakapp voor sociale zelfzekerheid

> Onderwerp: [[Onderwerp - Ondernemen-en-geld]] — Appidee voor dagelijkse spraakoefening sociale zelfzekerheid, beter dan Elsa Speak

## Kern
- Nathan wilde een app die dagelijks sociale gesprekken oefent en zelfzekerheid opbouwt. Elsa Speak richt zich op uitspraak, dus dit is een ander idee.
- Het dichtstbijzijnde bestaande: Talkit (3D-wereld met AI-avatars, maar Engelstalig taalonderwijs) en Social Dojo (AI-platform tegen sociale angst).
- Nathan wilde een game-achtige aanpak zoals Duolingo, met een personage dat rondloopt op een groot evenement en echte gesprekken voert.
- Claude schreef een bouwprompt voor Lovable, Replit of Base44, en daarna een startprompt voor Claude Code om de app zelf te bouwen.

## Over Nathan
- Wil zijn sociale zelfvertrouwen en communicatie verbeteren.

## Uitgewerkt
- Concept "SocialXP": 2D top-down wereld (een house party), echte gesprekken met AI-personages via spraak of tekst, gamification met XP, streaks, levels en badges.
- Stack voorgesteld: React en TypeScript, Tailwind, framer-motion.
- Spraak: Web Speech API (gratis, geen sleutel); als reserve Whisper of Deepgram (gratis tier); tekst-naar-spraak via ElevenLabs free tier.
- Sleutels alleen als naam genoemd (Anthropic API key, ElevenLabs key in `.env`), geen waarden.

## Verwant
[[nathans-levensplan|Nathans Levensplan]] [[nathans-ideaal-leven|Nathans Ideaal Leven]]
