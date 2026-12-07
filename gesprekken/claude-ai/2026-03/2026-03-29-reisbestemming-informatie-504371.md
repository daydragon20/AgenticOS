---
bron: claude-ai
datum: 2026-03-29
titel: "Reisbestemming informatie"
beurten: 50
id: 50437191-0cb6-45d4-b0cd-caca378d5c4b
tags: [gesprek, claude-ai]
samenvatting: "n8n draait; bottleneck is veel websites met AI maken; lead scraping, outreach"
---

# n8n-workflow: van klant-PDF naar een live website

> Onderwerp: [[Onderwerp - Websites-en-klanten]] · Project: [[Project - WEBSITES]] — n8n draait; bottleneck is veel websites met AI maken; lead scraping, outreach

## Kern
- Nathan wil klanten-websites met AI maken en leads zoeken. Zijn bottleneck: veel websites snel maken, zonder dat elke site een uur handwerk kost.
- Gekozen eerst: de website-generatie-pipeline. De klant stuurt de ingevulde vragenlijst als PDF naar Outlook; n8n leest de mail; de tekst gaat naar een lokaal model (Ollama, met OpenAI als terugval); de HTML wordt opgeslagen in Supabase en gedeployed naar Vercel; Nathan keurt goed voordat de klant hem krijgt.
- Probleem: de Outlook-callback vraagt een publieke HTTPS-URL, dus localhost werkt niet. Oplossing: Cloudflare Tunnel (gratis) of ngrok.
- Het gesprek eindigde met een setup-gids en een workflow-JSON, die Nathan wilde laten verbeteren.

## Over Nathan
- Zijn pc: 32 GB RAM, NVIDIA-GPU met 11 GB VRAM, Windows 11.
- Op het begin van het gesprek draaide n8n al, zonder workflows.

## Uitgewerkt
Workflow zoals Nathan hem aanvulde:
1. Input: de vragenlijst van de klant. Die bepaalt de kwaliteit.
2. Prompt builder in n8n: bedrijf, locatie, doel, features en stijl.
3. Generator: een lokaal model (Mistral of Llama) maakt HTML en CSS.
4. Verbeteragent: een tweede AI polijst de code, lokaal of in de cloud.
5. Validatie: werkt de HTML, geen errors, mobiel oké.
6. Opslaan als index.html en style.css, deployen naar Vercel, live preview-link.
7. Nathan reviewt; de klant krijgt de link en geeft feedback; aanpassingen; live zetten.

Modeladvies: start met mistral-nemo:12b op 11 GB VRAM; mistral:7b voor snelheid, llama3.1:8b voor kwaliteit.

Valkuilen uit het gesprek: slechte prompts, geen templates, te veel automatisatie en geen sales-focus. Fasering: eerst de basissite met handwerk, dan de polijstagent, dan bijna volledig automatisch.

## Verwant
- [[ai-automation-agency|AI Automation Agency]]
- [[agency-website-business|Agency Website Business]]
