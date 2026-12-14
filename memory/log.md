# Dagelijks Log

## 2026-12-10
- **Pleitnota voor de directeur van Vita et Pax** gemaakt in `wiki/pleitnota-directeur/`: het voorstel (`voorstel-aan-de-directie.pdf`, gebouwd met `python3 bouw.py` uit `instellingen.json`) en een privé-gespreksplan (`gespreksplan-prive.md`)
- **Voorstel**: examencommissie studeren op school (vanaf 4 jan 2027), één vaste vrije dag buiten school (nu maandag, instelbaar) en een vast beginuur van 9u20; proefperiode met evaluatie en stopclausule
- **Kader gevonden**: onder de 18 volstaat de Examencommissie niet voor de leerplicht; een gecombineerd traject kan met goedkeuring van directie én klassenraad. Schoolreglement 26-27: 3.1.7 (toestemming directeur voor schoolvervangende projecten), 3.1.6 (examendagen gewettigd), 2.3 (derde graad mag een lesuur later starten)
- **Vrije dag = eigen project** (AI-recruitmenttool) samen met Matthias in Heist-op-den-Berg, onbetaald, mogelijk een toekomstige onderneming. Onbetaald werk bij een commercieel bedrijf valt niet onder de vrijwilligerswet (alleen non-profit) en kan als verkapte arbeid gelden; daarom in het voorstel als *eigen project met mede-oprichter*. Juridische vorm nog laten nakijken (ouders + arbeidsjurist of FOD WASO) en schriftelijk vastleggen met Matthias
- **11-12-2026 ingevuld**: 5e middelbaar, richting wiskunde-wetenschappen (officiële naam nog checken: aanbod derde graad vernieuwd op 1-9-2025), datum gesprek met de hand, geen naam/gsm van Matthias in het papier, uiterste einddatum september 2027, geen examendata of vakken meer in de planning. Slaaplog loopt van 22u tot schoolbegin
- **Voorstel herstructureerd**: opent nu met de twee vragen (vrije dag + elke dag een uur later), daarna de argumenten per vraag, en pas achteraan de proefperiode en het veiligheidsnet. Gespreksplan en pitch aangepast aan die volgorde
- **Open**: statuut (regelmatig of vrije leerling) en gevolgen voor leerplicht/schooltoeslag laten bevestigen door school en AgODi/CLB; geen officieel schoolmotto op vitaetpax.be gevonden; juiste titels directeur en leerlingbegeleiding zelf bevestigen

## 2026-10-07
- **Scout Atlas v3**: de eerste film als basis genomen en veel leesbaarder gemaakt (grotere tekst, langere leestijd, 2:20). Erbij uit v2: draaiende 3D-rugzak, kubuslandschap, startscherm en afspeelbalk, en de dataverkenner die na de film opent. Stem eruit, het slotstuk met het notitieblok eruit, een land minder (24 landen; Portugal 89,96 bovenaan). PR #3 bijgewerkt
- **Les**: in de race moet de getoonde score gelijk zijn aan waarop de rijen sorteren (tussenstand), anders lijkt de volgorde fout. Alle uitkomsttekst in de film wordt uit de data afgeleid
- **Controle**: 645 getallen in beeld vs een onafhankelijke herberekening uit de ruwe JSON, 0 fouten

## 2026-10-05
- **Stem Scout Atlas gemaakt** met Fish Audio (`s2.1-pro-free`, 24 zinnen, ±1 min, gratis) en ingebakken (commit 333429a in `animaties`). Les: een nieuw gratis Fish-account is niet "unlimited" (8.000/maand), maar het gratis model volstaat. Examencommissie gebruikt géén Fish (lokale SAPI/Piper). Sleutel stond in een chat → vernieuwen
- **Scout Atlas 2027 v2**: film herbouwd op tempo en gevoel (3:28, 80 BPM, spanningsboog) i.p.v. sneller: proloog met zonsopgang, draaiende 3D-rugzak, kubuslandschap van 4.700 scores, afvaltocht 25 → 1. (Vervangen door v3 op 7 okt.) Daarna een verkenner met alle data (zoomen/slepen, ranglijst, gewichten, CSV). PR #3 in `animaties`
- **Datafouten gevonden en opgelost**: Polen hoort vóór Oostenrijk, Frankrijk vóór Montenegro (afronding); categoriescores nu gewogen; oorzaak "Griekenland 87 onderaan" = sorteren op onzichtbare tussenstand
- **Inzicht**: de winnaar wint geen enkele categorie, maar heeft de hoogste "bodem" (laagste categorie 85,6) → consistentie wint
- **Drie inspiratievideo's** beeld per beeld geanalyseerd → `skills/motion-design.md`; stem-pijplijn → `skills/fish-audio.md`

## 2026-07-28
- **Aflevering 1 herbouwd als echte 3D-wereld**: 6 geraymarcheerde werelden (kamer, veld, loods, beek, vijver, pianokamer), 48 camerashots met dolly/kraan/handheld, figuren met loopcyclus en poses, godsstralen en waterreflecties. Balk onderaan weg, partner heet nu Sander. 2D-versie bewaard als `film/archief-aflevering-01-2d.html`
- **Aflevering 1 "Stille Motor"** gemaakt: `film/aflevering-01-stille-motor.html` — 30 minuten, 12 scènes, alles procedureel in WebGL (gras met wind, stromend water, geraymarcheerde gezichten, godsstralen, noorderlicht). Fictieve dialoog, omgeving verwijst naar de repo; geen letterlijke tekst of projectnamen overgenomen
- **Framework AI** toegevoegd aan het brein: visiedocument "The Operating System for Autonomous Companies" opgesplitst tot atoomniveau in `wiki/business/framework-ai/` (hub + 12 atomen + integraal brondocument)
- Gekoppeld aan Business MOC, wiki-index, Brein-Kaart, NAVIGATION.md, memory/projects.md en CLAUDE.md
- Beslissing vastgelegd: Rocadelo = het eerste bewijs (autonome recruitmentonderneming); Framework AI is de generalisatie daarvan
- Open vraag geparkeerd: aparte venture of paraplu boven Rocadelo/agency — beslissen na examencommissie (3 sept 2026)

## 2026-04-27
- AgenticOS opgezet: mapstructuur aangemaakt
- Stap 1 voltooid
