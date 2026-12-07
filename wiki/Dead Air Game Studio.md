# Dead Air Game Studio — wat een Claude-studio met Fish Drama 3 en blind keuren deed

**Bron (31-10-2026):** video "I Gave Claude 7 Days To Make the Most Realistic Murder Mystery Game (Fish Audio)" van Pat Simmons (gesponsord door Fish Audio), zijn blog, de gratis plugin `per-simmons/claude-game-studio` (MIT) en de Fish-docs. Volledig verslag: `C:\Dev\ONDERZOEK_GAMEKWALITEIT\VERSLAG_DEAD_AIR.md`; korte les voor de Regisseur: `C:\Dev\SALTWING\docs\v2\kwaliteit\LES-DEAD-AIR.md`.

## Kern
- 15 Claude-agents bouwden in 8 d 19 u een speelbare 3D-detective: $4.196 API-waarde, 9,7 miljard tokens (96 % cache-reads), Fish ≈ $1,40, RunPod ≈ $25. Personages realistisch maken was 18 % van de kosten en haalde nooit 7/10.
- **Wat voor ons nieuw is:** (1) stem als regie (Fish **Drama 3**: acteeraanwijzingen in `[haakjes]`, meerdere sprekers in één take, Voice Design uit tekst); (2) elke "verbeterd"-claim pas na een **blinde paar-vergelijking tegen de live versie** (de bouwer scoort zichzelf 1,5 punt te mild); (3) het **live beeld** keuren (live | render | referentie), niet de offline render; (4) UI-regels met een **toets** (≤ 20 woorden, één primaire actie, verboden jargon) en een **eerste-60-seconden-toets** met verse persona's; (5) licht bakken + held-metalen live; (6) tegoed/sleutels met een vervaldatum bijhouden.
- **Niet overnemen:** Mixamo (Nathan zei nee), Tripo/Rodin voor gezichten, RunPod nu, zijn murder-mystery-motor.

## Stem-feiten (31-10)
`drama-3` = header `model: drama-3` (zonder header valt Fish stil terug op betaalde `s2.1-pro`). $50 per miljoen bytes, **promo $10 tot 12-11-2026**; zonder krediet HTTP 402. Onze 36 regels kosten 2 cent. Het gratis `s2.1-pro-free` is hetzelfde model als `s2.1-pro` en doet `[pause]`/`[sighs]` (gemeten 31-10), maar toonaanwijzingen waren niet meetbaar. De gratis sleutel en `s2.1-pro-free` lopen af op **30-11-2026**. Vraag **V-22** aan Nathan: krediet storten.

## Waar het nu staat
In `LES-DEAD-AIR.md` §7 staan de taken A–G die de **eerstvolgende Regisseur-run als eerste** uitvoert; de les staat in alle rolpakketten (`packs.json`).

Zie ook [[Stranded-les Unreal en CC0]] (vorige les), [[Fish Audio TTS]] (eerdere test), [[ECLIPSE webgame]], [[Werkwijze visuele QA]], [[Meten wat er echt gebeurt]].
