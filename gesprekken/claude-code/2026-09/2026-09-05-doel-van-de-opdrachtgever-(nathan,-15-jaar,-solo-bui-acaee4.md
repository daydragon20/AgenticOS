---
bron: claude-code
datum: 2026-09-05
titel: "DOEL VAN DE OPDRACHTGEVER (Nathan, 15 jaar, solo builder, Belgie, Nede"
beurten: 15
id: acaee4fc
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoeksspoor 11: oude documenten als AI-voer (1351 bestanden in ECLIPSE_GDD) en live UI-generatie."
---

# Jarvis-onderzoek spoor 11: kennisbank en veilige live UI (verificatie)

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoeksspoor 11: oude documenten als AI-voer (1351 bestanden in ECLIPSE_GDD) en live UI-generatie.

## Kern
- Een verificatie-agent kreeg ronde 1 over twee dingen: hoe maak je Nathans oude documenten tot AI-voer (kennisbank) en hoe genereer je veilig live UI.
- Gemeten corpus: in `C:\Dev\ECLIPSE_GDD` 1351 markdown+HTML-bestanden (1080 HTML), 1552 JSON, circa 9,1 MB markdown; AgenticOS voegt 64 bestanden toe. Dat is te klein voor een zware RAG-stack.
- Conclusie ronde 1: begin met agentic search (grep/glob + manifest) zoals Claude Code zelf; voeg voor snelle HUD-tegels een hybride index toe. Voor UI: laat de AI een JSON-beschrijving leveren die jouw vaste componenten invult, geen rauwe LLM-HTML.
- Het gesprek is afgekapt; de verificatie-uitkomst staat er niet in.

## Over Nathan
- 15 jaar, solo builder, Belgie; zijn oude voortgangsdocumenten (markdown/HTML) moeten voer voor de AI worden, niet UI. Zijn eigen regel is "meet, raad niet".

## Uitgewerkt
- Agentic search: ripgrep over ~9 MB in milliseconden, plus een `manifest.json` (pad, titel, koppen, mtime); totale antwoordtijd 2-15 s, te traag voor live HUD-tegels.
- Contextual Retrieval (Anthropic): per chunk 50-100 tokens context voor het embedden; geschatte eenmalige kosten ongeveer 2-3 dollar voor de hele bibliotheek (~2,5 miljoen tokens).
- Hybride zoeken (BM25 + vector + reranker): Anthropic mat 35% minder fouten met contextuele embeddings, 49% met BM25, 67% met reranker. BM25 is nodig voor exacte codes zoals "B-54", "M1.1", "DT_BodyDefs".
- Tools: bm25s (MIT, pure Python), LanceDB (Apache-2.0, embedded, ~11,4k sterren; Rust-wheelrisico op Windows), sqlite-vec als alternatief, bge-reranker-v2-m3.
- GraphRAG van Microsoft is in maintenance mode; LightRAG (MIT, 39,4k sterren) is zwaarder dan nodig.
- Veilige UI: A2UI (Google, Apache-2.0, 16,3k sterren) is een declaratief dataformaat met een catalogus van vooraf goedgekeurde componenten; Vercel AI SDK RSC is experimenteel; Claude structured outputs garanderen een geldig schema.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]] · [[controletoren-eclipse|Controletoren ECLIPSE]]
