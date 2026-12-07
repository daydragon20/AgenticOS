---
bron: https://developer.mozilla.org/docs/Web/API/Gamepad/vibrationActuator
datum: 2026-12-02
thema: 8 Vliegen en landen voelt echt
soort: techniek
licentie: MDN-tekst onder een Creative Commons-licentie (versie niet bevestigd); voorbeeldcode van MDN is doorgaans CC0 (niet gecontroleerd)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
De MDN-referentie voor `Gamepad.vibrationActuator`, het onderdeel van de W3C-Gamepad-specificatie waarmee een webspel de trilmotoren van een controller aanstuurt via `playEffect()`. Laatst gewijzigd op MDN: 2025-12-27. Een tweede MDN-pagina (`GamepadHapticActuator/playEffect`) beschrijft de types `dual-rumble` en `trigger-rumble` met `duration`, `startDelay`, `weakMagnitude`, `strongMagnitude` (0 tot 1) en bij triggers `leftTrigger` en `rightTrigger`.

## Waarom waardevol voor EL CARTEL
- Een goedkope manier om stall, harde landing, inslag of turbulentie voelbaar te maken: een korte `dual-rumble` bij een landing, een aanhoudende lichte trilling bij het overtrekken.
- Geeft ook foutafhandeling (`NotSupportedError`) en dat effecten per controller kunnen verschillen.
- Gemeten bij de bron (MDN browser-compat-data): `playEffect` in Chrome sinds 68, Safari sinds 16.4, Firefox niet (false). Dus werkend voor de meeste spelers op Chrome en Edge, met terugval op niets in Firefox.

## Hoe te gebruiken
Gewoon de API gebruiken; altijd feature-detecteren (`gamepad.vibrationActuator?.playEffect`), nooit op het bestaan rekenen. Het is een functie, geen meetlat voor gevoel: de sterkte en het patroon moeten we zelf afstellen op het vlieg- en landingsgevoel.

## Links
- https://developer.mozilla.org/docs/Web/API/Gamepad/vibrationActuator
- https://developer.mozilla.org/en-US/docs/Web/API/GamepadHapticActuator/playEffect
- Specificatie: https://w3c.github.io/gamepad/#dom-gamepad-vibrationactuator

## Onzeker
- MDN markeert de functie als "Limited availability", niet Baseline; de lijst per browser kwam alleen uit de compat-data (Edge-waarde ziet er verdacht oud uit en is niet gecontroleerd).
- Of trigger-rumble in browsers werkelijk werkt op echte controllers is niet getest.
- Ook niet getest: effect op een toetsenbord-en-muis-publiek (dat is waarschijnlijk de meerderheid op een browsergame).
