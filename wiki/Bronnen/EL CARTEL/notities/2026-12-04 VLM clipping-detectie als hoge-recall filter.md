---
bron: https://arxiv.org/abs/2607.25921
datum: 2026-12-04
bron-datum: arXiv v1, 28 juli 2026 (IEEE Conference on Games 2026)
thema: 6 AI-agents die games bouwen (keuring van beeld)
soort: paper (meting van zes visie-taalmodellen)
licentie: arXiv perpetual non-exclusive license (geen CC); geen code of data vrijgegeven
commercieel: onbekend (lezen en de getallen met bronvermelding citeren mag; tekst niet overnemen)
tags: [el-cartel, bron]
---

## Wat het is
Onderzoekers van Sony Interactive Entertainment (Londen) lieten een verkenningsagent door een Godot-demo (third-person shooter) lopen en legden frames vast waarin de camera of het personage door geometrie zakt. Met 2.936 frames (516 met clipping) maten ze zes visie-taalmodellen: Gemini 3.1 Flash, GPT-5.5, Qwen3-VL-30B, Gemma-4-31B, Llama-4 Scout en Ministral-3-14B. Ze testten drie sets normale frames: makkelijk, moeilijk (bijna-fouten) en willekeurig, telkens 500 tegen 500, en vier soorten prompts.

## Waarom waardevol voor EL CARTEL
- Het voegt iets toe aan [[2026-12-03 VideoGameQA-Bench]], waar clipping met 87,8 % het best scoort: hier zie je dat die score instort tegen moeilijke negatieven. De recall ligt tussen 65,8 % (Qwen) en 86,0 % (Gemma), maar de precisie zakt van 72 tot 91 % op makkelijke frames naar 50,9 tot 57,5 % op moeilijke: bijna gokken. Gemini 3.1 Flash was het best en het stabielst (nauwkeurigheid 85,0 / 60,7 / 71,6).
- Een concrete promptles: specifieker vragen maakt het vaak slechter. Bij GPT-5.5 viel de recall van 74,0 % naar 25,6 % met een specifieke clipping-prompt, bij Gemma naar 17,8 % met extra context. Een algemene "zoek elke visuele fout"-prompt was de veiligste.
- De conclusie past op onze blinde keurder: gebruik een model als eerste zeef die veel kandidaten doorlaat, met een tweede stap (een mens of een andere controle) erachter, nooit als losse rechter over beeld.

## Hoe te gebruiken
- Als meetlat voor onze beeldkeuring: onze ijkset moet moeilijke negatieven bevatten (bijna-clipping die correct is), anders meet je een te mooie precisie. Een keurder die op makkelijke nulparen 85 % haalt, kan op echte twijfelgevallen op toeval zitten.
- Prompts eerst ijken op recall voor je ze specifieker maakt. Geen code of data om over te nemen; alleen de opzet en de getallen, met bronvermelding.

## Links
- Paper: https://arxiv.org/abs/2607.25921
- Volledige tekst: https://arxiv.org/html/2607.25921
- Verwant: [[2026-12-03 VideoGameQA-Bench]] (deels dezelfde auteurs: Zadtootaghaj en Barman)

## Onzeker
- Eén spel (een Godot-demo met grijze, eenvoudige geometrie), één soort fout; of het zo uitvalt bij een realistische tropische scène met bladeren en water, is onbekend. Waarschijnlijk zijn er dan meer bijna-fouten, dus eerder slechter.
- Geen F1 in het paper; een eigen afgeleide F1 op de willekeurige set (Gemini rond 74, GPT-5.5 rond 68) is mijn berekening, niet die van de auteurs.
- Geen code, data of promptteksten online gevonden; de modelversies (o.a. "Lite-Preview" bij Gemini) zijn snel verouderd.
