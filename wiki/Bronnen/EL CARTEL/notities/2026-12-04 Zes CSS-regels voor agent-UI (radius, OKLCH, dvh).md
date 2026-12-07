---
bron: https://developer.mozilla.org/en-US/docs/Web/CSS/color-interpolation-method ; https://web.dev/blog/viewport-units
vondst: https://www.tiktok.com/@charles.unemployed/video/7708439548958723348
datum: 2026-12-04
thema: AI-agents die schermen bouwen (website-business, apps, HTML-menu's en statuspagina's)
soort: werkwijze (ontwerpregels, nagekeken tegen MDN en web.dev)
licentie: n.v.t. (regels en CSS-standaarden; geen code overgenomen)
commercieel: ja
tags: [el-cartel, bron]
---

# Zes CSS-regels die een agent-UI minder "AI" maken

## Wat het is
Een TikTok van Charles (@charles.unemployed) geeft regels die je een agent meegeeft als hij schermen bouwt. Ik heb ze nagekeken tegen MDN en web.dev:

1. **Geneste hoeken:** binnenradius = buitenradius − padding. Een kaart met 16 px radius en 8 px padding krijgt binnenin 8 px. Anders lijken de hoeken niet parallel en ogen ze "net niet". (Algemene ontwerpregel, wiskundig juist voor concentrische hoeken.)
2. **Randen met alpha:** een rand als halfdoorzichtige kleur (bijvoorbeeld zwart of wit op 10 %) in plaats van een vaste grijstint, zodat hij op elke achtergrond meekleurt.
3. **Kleuren in OKLCH:** `oklch(L C H)` heeft een lichtheid die je oog als gelijk ervaart. Een palet maken door alleen L te verschuiven geeft gelijkmatige stappen, wat met HSL niet lukt.
4. **Verlopen in OKLCH:** `linear-gradient(in oklch, blauw, rood)`. Bevestigd door MDN: zonder `in ...` mengt de browser in Oklab, en met `in oklch` kies je zelf de kleurruimte en de richting van de tint (`shorter`, `longer`, `increasing`, `decreasing`). Zo voorkom je het grauwe midden in een verloop.
5. **`dvh` in plaats van `vh`:** op gsm verandert de zichtbare hoogte als de adresbalk in- en uitschuift; `100vh` houdt daar geen rekening mee, `100dvh` wel. Bevestigd door web.dev: `svh`, `lvh` en `dvh` werken in Safari vanaf 15.4, Chrome vanaf 108 en Firefox. Let op: een WebKit-bug meldt een fout in Safari 15.6.
6. **`mix-blend-mode: multiply` voor productfoto's op wit:** de witte achtergrond van de foto "verdwijnt" dan in een gekleurde kaart. Werkt alleen goed op lichte achtergronden.

## Waarom waardevol
Dit zijn kleine, controleerbare regels, precies het soort dat een script of een lint-regel kan nakijken (zie Nathans regel "wat een script kan, doet een script"). Ze vullen de lijst van Vercel in [[notities/2026-12-03 Impeccable en Hallmark ontwerpkeurders]] aan met kleur en hoeken. Bruikbaar voor de website-business, de statuspagina voor Nathan, uitleg-HTML en eventuele HTML-menu's of een trailerpagina van EL CARTEL. Voor de HUD in Unreal (UMG) gelden ze niet letterlijk, maar regel 1 en 3 (concentrische hoeken, gelijkmatige lichtheid) wel als ontwerpgedachte.

## Hoe te gebruiken (een lat, nooit namaken)
- Neem ze op in de eigen ontwerpregels voor agents als **controleerbare** punten: `100vh` in de code is een waarschuwing; geneste radius groter dan buitenradius min padding is een waarschuwing; verlopen zonder `in oklch` of `in oklab` tussen ver uit elkaar liggende kleuren zijn een waarschuwing.
- Test regel 5 op een echte gsm (Safari en Chrome), niet alleen in de desktopbrowser.
- Een regel is een vloer, geen stijl: Nathan wil nog altijd drie echt verschillende richtingen met een eigen kleurplan in hex (of OKLCH).

## Links
- MDN, kleurinterpolatie in verlopen: https://developer.mozilla.org/en-US/docs/Web/CSS/color-interpolation-method
- web.dev, kleine, grote en dynamische viewport-eenheden: https://web.dev/blog/viewport-units
- WebKit-bug over `dvh` in Safari 15.6: https://bugs.webkit.org/show_bug.cgi?id=242758
- TikTok: https://www.tiktok.com/@charles.unemployed/video/7708439548958723348
- Verwant: [[notities/2026-12-03 Impeccable en Hallmark ontwerpkeurders]], [[notities/2026-12-03 Webdesign met Claude taste-skill en 3D-site]], [[notities/2026-12-03 Frontend Design en Code Review plugins]], [[charles-skills]]

## Foto's
Geen.

## Onzeker
- De TikTok heb ik niet bekeken; de regels komen uit de melding. Of de maker dezelfde Charles is als die van [[charles-skills]] (Charles Liu), weet ik niet.
- Regels 1, 2 en 6 zijn gangbare ontwerppraktijk, niet in een standaard vastgelegd; regel 3 en 6 heb ik niet apart op MDN nagelezen.
- De Baseline-status van `in oklch` in verlopen las ik niet in de compatibiliteitstabel (die laadde niet); volgens MDN-tekst werkt het in de huidige grote browsers.
