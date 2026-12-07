---
bron: claude-ai
datum: 2026-04-14
titel: "Productieve activiteiten na tandheelkundige ingreep"
beurten: 12
id: 3f83839f-e3d4-4391-a3cd-36bdac1492e0
tags: [gesprek, claude-ai]
samenvatting: "Wijsheidstanden laten trekken; zoekt productieve activiteiten zonder scherm"
---

# Productieve activiteiten na tandheelkundige ingreep

> Onderwerp: [[Onderwerp - Gezondheid-en-sport]] — Wijsheidstanden laten trekken; zoekt productieve activiteiten zonder scherm

## Kern
- Nathan liet de dag ervoor vier wijsheidstanden trekken en had zwelling. Hij zocht rustige, productieve bezigheden zonder scherm.
- Claude gaf luister- en schrijfideeën voor de business.
- Nathan beschreef daarna zijn website-business: Claude Code met skills, Supabase en Stripe, en agents die vanuit één prompt werken.
- Claude schetste de flow en maakte een visuele versie.

## Over Nathan
- Vier wijsheidstanden in één keer laten trekken; op dag 2 nog zwelling.

## Uitgewerkt
- Flow zoals Nathan hem beschreef:
  - Triggers: Nathan stuurt de eerste mail naar de klant (handmatig); klantfeedback of een antwoord start de AI voor de tweede mail; later meer triggers.
  - Supabase: het geheugen. Koppelt elke klant aan zijn site, slaat de mailgeschiedenis en de fase op (onboarding, feedback, live), en alle info die de AI nodig heeft.
  - Agent: mail binnen, n8n pakt het op, Supabase opzoeken, Claude-agent beslist (antwoord sturen, Claude Code voor een site-aanpassing, of een Stripe-actie zoals factuur of betaling), uitvoeren, Supabase bijwerken.
  - Claude Code bouwt de site met de eigen skills, zodat die niet AI-achtig ogen.

## Verwant
- [[Project - WEBSITES]]
- [[ai-automation-agency|AI Automation Agency]]
