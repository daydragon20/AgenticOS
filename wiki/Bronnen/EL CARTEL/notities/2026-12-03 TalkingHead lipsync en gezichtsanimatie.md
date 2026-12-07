---
bron: https://github.com/met4citizen/TalkingHead
datum: 2026-12-03
thema: 4 Realistische mensen en menigtes op het web
soort: bibliotheek (three.js, gezichtsanimatie en lipsync)
licentie: MIT (LICENSE-bestand aanwezig); voorbeeldavatars hebben eigen licenties
commercieel: ja (code); voorbeeldavatars deels nee
tags: [el-cartel, bron]
---

## Wat het is
Een JavaScript-klasse op three.js die een GLB-personage in realtime laat praten: lipsync op visemes, oogcontact, knipperen, stemmingen, emoji-gezichten en lichaamsgebaren. Het personage heeft een Mixamo-achtige rig nodig plus de 52 ARKit-blendshapes en 15 Oculus-visemes. 1727 sterren, laatste push 04-11-2026.

## Waarom waardevol voor EL CARTEL
- Dialoog met een opdrachtgever, contact of agent in close-up (cockpit, kantoor, hangar) wint enorm aan geloofwaardigheid als de mond echt meebeweegt met de stem.
- Er is een `avatarOnly`-modus (experimenteel) waarmee je het personage in je eigen scene en renderer hangt in plaats van een aparte canvas; dat maakt het bruikbaar binnen de game.
- Lipsync kan op tekst (ingebouwde taalmodules, o.a. Engels en Duits), op tijdstempels van een TTS, of via de zusterprojecten HeadTTS (in de browser) en HeadAudio (audiogestuurd, zonder transcript).
- Werkt met een CC0 MPFB-avatar, zie [[2026-12-03 MPFB2 realistische mensen uit Blender]].

## Hoe te gebruiken
- Code is MIT: mag commercieel, met copyrightvermelding.
- Gebruik NIET de voorbeeldavatars `brunette.glb` (Ready Player Me, CC BY-NC) en `avatar.glb` (Avaturn, niet-commercieel). Alleen `mpfb.glb` is CC0.
- Bruikbaar als meetlat voor wat "geloofwaardig pratend gezicht in three.js" betekent; eigen personages moeten de genoemde blendshapes krijgen.
- Externe TTS-diensten (Google, Azure, OpenAI) kosten geld en sturen tekst naar buiten: eerst kiezen voor vooraf opgenomen of lokaal gegenereerde stemmen.

## Links
- Repo: https://github.com/met4citizen/TalkingHead
- HeadTTS: https://github.com/met4citizen/HeadTTS
- HeadAudio: https://github.com/met4citizen/HeadAudio
- Demo's en video's: gelinkt bovenaan de README

## Onzeker
- `avatarOnly` heet in de README zelf experimenteel; samenwerking met de eigen render-loop, schaduwen en post-processing van EL CARTEL is niet getest.
- Kost per pratend gezicht (CPU voor blendshapes, geheugen) is niet gemeten; bedoeld voor één of enkele personages tegelijk, niet voor menigtes.
- Nederlandstalige lipsync zit niet in de ingebouwde modules; daarvoor is een eigen taalmodule of een TTS met visemes nodig.

## Aanvulling 2026-12-07: audiogestuurde lipsync (HeadAudio en wLipSync)
Twee MFCC-bibliotheken voor lipsync op het geluid zelf, zonder transcript. Beide zijn MIT (LICENSE-bestand aanwezig) en beide zijn alleen een meetlat: een mond die meebeweegt met een stem op een bestand of live stream.
- **HeadAudio** (https://github.com/met4citizen/HeadAudio, zelfde maker als TalkingHead; 61 sterren, laatste push 16-11-2026). Audio-worklet die Oculus-visemes levert, past direct op het 15-visemesysteem hierboven. Het getrainde Engelse model `model-en-mixed.bin` is 14 kB. De README meet <0,1 ms voor het verwerken van één blok van 128 samples en schat ongeveer 50 ms vertraging van begin tot eind (met 50-100 ms aanbevolen compensatie). De README noemt zelf als nadeel: spraakdetectie en voorspelling zijn zwak bij veel ruis, en het is minder nauwkeurig dan de tekstgestuurde route van TalkingHead. De kandidaat https://github.com/kyr0/HeadAudio is een fork (0 sterren, 7 commits achter op het origineel): niet gebruiken, het origineel is dit.
- **wLipSync** (https://github.com/mrxz/wLipSync, 87 sterren, versie 1.3.1 van 06-08-2026), poort van het Unity-project uLipSync naar WebAudio met een kleine WASM-kern. Geeft per klank een gewicht en een volume; het meegeleverde voorbeeldprofiel heeft A, I, U, E, O plus een S en komt met een three.js/VRM-voorbeeld. Het verschil met HeadAudio: een profiel moet je zelf kalibreren, en dat kan alleen in Unity met uLipSync (de README zegt dat dit project geen eigen tool daarvoor heeft). Daardoor kun je in theorie een stem of taal (bv. Nederlands) kalibreren, maar het kost een Unity-stap die Nathan niet in zijn pijplijn heeft. Het geeft vijf klinkers, geen 15 visemes: een eigen mapping naar de blendshapes is nodig.
- Keuze voor EL CARTEL: eerst HeadAudio (pretrained, past op TalkingHead en MPFB-avatars), wLipSync alleen als een eigen taal of stem gekalibreerd moet worden. Niets van beide uitgevoerd of gemeten door ons; de cijfers hierboven zijn de eigen claims van de README.
