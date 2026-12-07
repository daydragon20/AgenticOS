---
bron: https://zenodo.org/record/8127870 (project- en downloadpagina: https://www.ianxmason.com/100style)
datum: 2026-12-03
bron-datum: gepubliceerd 2022-05-04 (Zenodo, laatste wijziging 2023-07-10); paper arXiv 2201.04439
thema: 4 Realistische mensen en menigtes
soort: dataset (motion capture, BVH)
licentie: CC BY 4.0 (Zenodo-record en projectpagina). Vermelding: "The 100STYLE Dataset - Ian Mason"
commercieel: ja (met naamsvermelding)
tags: [el-cartel, bron]
---

## Wat het is
Een motion-capture-set van Ian Mason, Sebastian Starke en Taku Komura met 100 manieren van lopen, ruim vier miljoen frames op 60 fps, opgenomen met een Xsens-pak op een skelet van 28 botten. Per stijl zijn er vaste bewegingstypes: vooruit lopen en rennen, achteruit, zijwaarts, stilstaan en overgangen. Bestanden heten `<Stijl>_<Type>.bvh`. Stijlen zijn onder meer Neutral, Old, Heavyset, Depressed, Drunk, Proud, Rushed, Strutting, HandsInPockets, OnPhoneLeft en OnPhoneRight en CrowdAvoidance, naast speelse (Penguin, Zombie, Aeroplane). Er is ook een bewerkte versie voor machine learning (met fases en voetcontacten).

Let op twee afwijkingen van de bewering: de clips zijn geen loops (elke opname begint en eindigt met een T-pose en heeft extra frames ervoor en erna; `Frame_Cuts.csv` geeft de snijpunten), en de ~16 GB is de optelsom van twee bestanden: de ruwe BVH's zijn maar 1,47 GB, de bewerkte ML-data 14,75 GB.

## Waarom waardevol voor EL CARTEL
- Een menigte ziet er echt uit als niet iedereen op dezelfde manier loopt. Deze set geeft per type persoon een eigen gang: oud, zwaar, haastig, met handen in de zakken, kijkend op de telefoon, uitwijkend voor anderen. Dat vult wat [[2026-12-03 CMU Motion Capture Database]] (algemene opnames, geen stijlen) en [[2026-12-03 Quaternius Universal Animation Library]] (één set cycli) niet geven.
- Het zijn een paar tientallen realistische stijlen die je kunt kiezen voor eilandbewoners, plus idle en overgangen. De speelse stijlen zijn voor ons niet nodig.
- Er is een geretargete versie op een geskinde figuur van Daniel Holden (https://github.com/orangeduck/100style-retarget), wat de stap naar een rig scheelt.

## Hoe te gebruiken
- Alleen de ruwe BVH's (1,47 GB) zijn interessant; de 14,75 GB bewerkte data niet downloaden. Opslagregel: boven 2 GB eerst kijken, boven 5 GB vragen; deze 1,47 GB kan, maar dan buiten de repo, met pad en sha256 vastgelegd. Nu niets gedownload.
- Kies een handvol stijlen, snijd met `Frame_Cuts.csv`, maak lussen van een stuk vooruit lopen (de opnames zijn lang en niet cyclisch, dus een lus vraagt opschonen van voetglijden), retarget op de MPFB-rig ([[2026-12-03 MPFB2 realistische mensen uit Blender]]) en bak als korte GLB-clips.
- CC BY 4.0: vermelding in de credits. Meetlat voor loopvariatie, geen set om volledig over te nemen.

## Links
- Zenodo: https://zenodo.org/record/8127870
- Projectpagina met stijllijst en losse BVH's: https://www.ianxmason.com/100style
- Paper: https://arxiv.org/abs/2201.04439
- Geretarget: https://github.com/orangeduck/100style-retarget

## Onzeker
- De licentie van de geretargete versie op GitHub is niet nagekeken.
- Stijlen zijn voor een neutrale persoon opgenomen; geen kinderen, geen groepen en geen contact tussen mensen.
- Kwaliteit per clip (voetglijden, ruis) niet gekeurd; 28 botten, dus geen vingers of gezicht.
- Het aantal bestanden en frames per bestand staat niet op de pagina; mijn schatting (~5.000 frames) is alleen een rekensom.
