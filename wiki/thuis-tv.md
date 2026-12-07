# Thuis TV

Nathans eigen tv-systeem: de Philips OLED (Android TV 11) draait de app **Thuis TV**, iedereen in het gezin bedient hem met
de gsm-app **Remote** (`remote-proto.vercel.app`), en **JARVIS** antwoordt op vragen en bedient de tv met gewone zinnen.

## Waar alles staat (30-10-2026)
- Bron: `C:\Dev\THUIS_TV\remote-proto` (git). Gsm-app `index.html`, tv-pagina `tv/index.html`, kunst `art.js`, API's in `api/`.
- Live: `remote-proto.vercel.app` (gsm) en `/tv/` (geladen door de tv-app). Deploy: `vercel deploy --prod --yes`.
- Tv-app (APK) v22 staat op de tv en als `tv.apk`; de Android-bron staat alleen in de cloud-sessie die het bouwde.
- Testhulp voor de echte tv: `Downloads\ThuisTV\ThuisTV\test-agent2.bat` (opdrachten in `data\agent\in`).

## Stand na 30-10 avond
- **Outlook-gezinsagenda werkt**: gewone Microsoft-aanmelding met PKCE i.p.v. een code. De code-aanmelding zegt bij een
  kinderaccount altijd "verlopen" (zie [[Examencommissie Strategie]] voor de examen-app, die hetzelfde probleem had).
  Getest: aanmelden → "Your family" → 10 afspraken op de tv.
- **Rustscherm = kunstwerk**: zes stijlen (Papierland, Bauhaus, Inktbergen, Ritme, Kleurveld, Noorderlicht) in tien
  kleuren; per persoon alle / eigen selectie / één vast, wisselen per dag, week of elke keer; vormen en beweging;
  klok ook langs de hoeken op derden en gulden snede. Gsm toont een galerij met echte voorbeelden.
- **Muziek**: "tv, zet Coldplay op" (JARVIS → Spotify op de tv), pauze/volgende met vaste zinnen, "nu speelt" op het
  rustscherm (ook als een gsm via Bluetooth naar de Bose speelt).
- **Startscherm**: duidelijke vlakken in elke sfeer, info-blokken onderaan met grafieken (temperatuurcurve, koerslijntjes,
  agenda-tijdlijn), grote zijbalk, minder kleine tekst.
- Bose SoundTouch SA-5: stroombesparing uit (de tv ging mee uit na 20 min stilte).

## Lessen
- Een cloud-sessie die op de gebruikslimiet stopt, neemt zijn scratchpad mee: alles wat niet gedeployed of naar de pc
  geschreven is, is weg. De bron is teruggehaald uit de Vercel-deploy.
- Zie ook [[Meten wat er echt gebeurt]] en [[De Wachter]].
