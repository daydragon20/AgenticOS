# REA — Reverse Engineer Anything (skill)

**Bron:** https://github.com/morluto/rea (MIT, npm `rea-agents`), commit `72d5e72` van 08-11-2026.
**Opgeslagen:** `AgenticOS\skills\reverse-engineer-anything\` (SKILL.md + 7 referentiebestanden).
Installeren als echte MCP-server (niet gedaan): `npx rea-agents setup`; de CLI zonder MCP: `npx -y rea-agents@latest analyze-javascript-application <pad> --json`.

## Wat het is
Een MCP-server + skill die **verscheepte software** uit elkaar haalt: native binaries (Ghidra/IDA), Electron/ASAR en
JavaScript-bundels, APK/IPA, .NET, firmware, PyInstaller, en een **lopende webpagina** observeren (netwerkverkeer,
browser-scenario's, HAR-captures). Ook: een "AgentEnv"-bundel van een webapp opnemen.

## Wat het NIET is (gemeten 08-11)
REA analyseert **geen video**. Op een X-video (zoals THIN AIR, de skydive-demo) kun je het niet loslaten: er is geen
binary of bundel om te openen. Het werkt wél als de demo zelf ergens online staat (een three.js-pagina): dan
`capture_browser_scenario` / `analyze_javascript_application` op die URL of de gedownloade bundel, om de echte
techniek (wolkenshader, parafoil-fysica) te lezen. Voor de video zelf: stills per seconde nemen en ze naast je
eigen beelden leggen — zie [[Werkwijze visuele QA]]. Beste manier (09-11): `yt-dlp` haalt de video (X werkt), `ffmpeg -vf fps=1`
geeft één beeld per seconde op volle resolutie — veel beter dan screenshots van de speler (245 px verborg de chevron, risers en slider).

## Eerste gebruik
08-11-2026: SALTWING skydive-functie (springen uit het vliegtuig, parachute, Rosa neemt over). De video is met
stills geanalyseerd (17 beelden in `SALTWING\docs\v2\referentie\skydive\`), de spec staat in
`docs\v2\ontwerp\SKYDIVE.md`. Zie [[threejs-cinematische-technieken]].
