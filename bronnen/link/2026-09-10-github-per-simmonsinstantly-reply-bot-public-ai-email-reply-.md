---
soort: link
datum: 2026-09-10
titel: "GitHub - per-simmons/instantly-reply-bot-public: AI email reply bot that integrates with Instantly. Polls for new replie"
herkomst: https://github.com/per-simmons/instantly-reply-bot-public
gevonden_via: https://www.youtube.com/watch?v=3t2BotQNOTU
video: Stop Wasting Credits on Instantly's Reply Agent (Do This Instead)
kanaal: Pat Simmons
adres: https://github.com/per-simmons/instantly-reply-bot-public
tags: [bron, link]
---

# GitHub - per-simmons/instantly-reply-bot-public: AI email reply bot that integrates with Instantly. Polls for new replies, generates drafts with GPT-5, learns from feedback. · GitHub
GitHub - per-simmons/instantly-reply-bot-public: AI email reply bot that integrates with Instantly. Polls for new replies, generates drafts with GPT-5, learns from feedback. · GitHub 

 
 
 
 

 
 

 

 

 
 

 
 

 

 

 

 

 

 

 

 

 

 

 
 
 

 
 
 

 

 

 
 
 
 

 

 

 

 

 
 

 

 
 

 

 

 
 

 
 
 

 
 

 

 

 
 
 
 

 
 Skip to content 

 
 
 
 
 
 
 

 
 
 
 
 

 

 

 
 
 
 
 
 
 
 
 
 
 
 

 
 
 
 Navigation Menu Sign in Appearance settings Search / Sign in Sign up Appearance settings 
 

 
 
 
 
 
 You signed in with another tab or window. Reload to refresh your session. 
 You signed out in another tab or window. Reload to refresh your session. 
 You switched accounts on another tab or window. Reload to refresh your session. 

 
 
 
 Dismiss alert 

 
 
 

 

 

 
 
 
 
 
 
 
 
 
 
 
 {{ message }} 

 
 
 
 
 

 

 
 
 
 
 

 

 

 

 
 
 
 
 
 
 
 
 
 per-simmons
 
 / 
 
 instantly-reply-bot-public 
 

 Public 
 

 

 
 
 
 

 
 
 
 Notifications
 You must be signed in to change notification settings 

 

 
 
 
 Fork
 0 
 
 

 
 
 
 
 
 Star
 1 
 
 

 

 
 

 
 

 

 
 

 
 
 

 
 
 

 
 
 
 main Branches Tags Go to file Code Open more actions menu Latest commit   History 1 Commit 1 Commit Folders and files Name Name Last commit message Last commit date data/ memory data/ memory     public public     src src     .gitignore .gitignore     README.md README.md     components.json components.json     eslint.config.mjs eslint.config.mjs     next.config.ts next.config.ts     package-lock.json package-lock.json     package.json package.json     postcss.config.mjs postcss.config.mjs     tsconfig.json tsconfig.json     View all files Repository files navigation Instantly Reply Bot 
 A self-improving AI email reply agent for Instantly.ai cold outreach campaigns. Polls for incoming replies, generates contextual drafts with GPT-5, and learns from your feedback over time. 
 What it does 
 
 Polls Instantly every 60s for new replies on monitored campaigns 
 Classifies each reply (positive_interest, objection, information_request, not_interested, bad_timing, wrong_person, out_of_office) 
 Generates a draft in your voice using GPT-5 with a memory-augmented prompt 
 Two modes: draft approval (review before sending) or autonomous (auto-send after a delay) 
 Self-improving: your feedback updates a set of markdown "memory" files that feed back into the prompt 
 Unibox-style UI for reviewing drafts, editing, approving, rejecting, giving feedback 
 
 Stack 
 
 Next.js 16 (App Router) + TypeScript 
 Tailwind + shadcn/ui (black/white, no slop) 
 Neon Postgres (serverless) for state 
 OpenAI gpt-5.4 for generation and classification 
 Instantly API v2 for campaign/email integration 
 
 Setup 
 npm install
cp .env.example .env.local
 # Fill in your keys in .env.local 
npm run dev 
 Then: 
 
 Open http://localhost:3000 
 Edit your memory files on the Memory page — voice, company context, objection handling, rules, examples 
 Toggle monitored campaigns on the Campaigns page 
 Activate the bot on the Dashboard 
 Review drafts on the Drafts page as replies come in 
 
 Memory files 
 Five markdown files in data/memory/ shape the AI's behavior. They're injected into the system prompt every time a reply is generated: 
 
 
 
 File 
 Purpose 
 
 
 
 
 voice-and-tone.md 
 How you write — style, personality, punctuation habits 
 
 
 company-context.md 
 What your business does, pricing rules, CTA 
 
 
 common-objections.md 
 How to handle frequent responses 
 
 
 dos-and-donts.md 
 Concrete rules — banned words, structural constraints 
 
 
 example-replies.md 
 Curated good replies (auto-appended on approval) 
 
 
 
 Architecture 
 [Instantly Inbox]
 ↓ poll /api/v2/emails?email_type=received
[Deduplicate → Neon emails table]
 ↓ load thread + memory files → system prompt
[GPT-5 classifies + generates reply]
 ↓
 draft mode → Drafts queue → UI review → Approve/Edit/Reject
 autonomous → Scheduled send with configurable delay
 ↓
[POST /api/v2/emails/reply to Instantly]
 ↓ user feedback (thumbs + comment)
[Learner routes feedback → proposed memory updates]
 ↓ user approves
[Memory files updated → next reply uses new rules]
 
 ⚠️ Security note 
 All API routes are currently unauthenticated. Before deploying this to a public URL: 
 
 Add auth middleware (e.g. an API key header check, or NextAuth) 
 Remove or gate any test/dev routes 
 Rate-limit LLM endpoints to avoid surprise OpenAI bills 
 Don't commit .env.local (already in .gitignore ) 
 
 This is a personal tool — it assumes only you can reach it. Harden before shipping to others. 
 Deploying 
 Deploys cleanly to Vercel. Add INSTANTLY_API_KEY , OPENAI_API_KEY , and DATABASE_URL as environment variables. Memory files are seeded from the filesystem on first request, then stored in Neon. 
 License 
 MIT 
 About AI email reply bot that integrates with Instantly. Polls for new replies, generates drafts with GPT-5, learns from feedback. Resources Readme Activity Stars 1 star Watchers 0 watching Forks 0 forks Report repository Releases Packages Contributors Languages 
 

 

 

 
 

 

 

 

 
 
 
 
 
 
 
 
 
 You can’t perform that action at this time.
