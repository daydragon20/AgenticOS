---
bron: https://github.com/JSBSim-Team/jsbsim/blob/master/systems/Autopilot.xml
datum: 2026-12-05
thema: 8 Vliegen en landen voelt echt
soort: voorbeeld (regelkringen als XML in de JSBSim-repo)
licentie: systems/Autopilot.xml heeft geen eigen kop, dus de repo-licentie LGPL-2.1; systems/sperry-a2-autopilot.xml is GPL-2+ (kop in het bestand zelf gelezen, © 2010-2011 Anders Gidenstam), NIET LGPL zoals de zoeker meldde
commercieel: alleen als patroon; geen code of XML in een gesloten spel overnemen
tags: [el-cartel, bron]
---

## Wat het is
Twee kleine regelsystemen uit de actieve JSBSim-repo (laatste push 01-12-2026, 2.380 sterren). `Autopilot.xml` (Jon Berndt, 2009; laatste wijziging 2015, nog in `master`, gebruikt door o.a. de c172x en de global5000) is een koershouder als cascade: hoek tot de doelkoers wordt een gewenste rolhoek (begrensd op 0,524 rad, 30°), de rolhoekfout gaat door een PID (kp 30, ki 0,1, kd 0,1) die een gewenste rolsnelheid geeft (begrensd op 0,174 rad/s, ongeveer 10°/s), en de rolsnelheidsfout gaat door een tweede regelaar (kp 2,5) en een vertragingsfilter naar het rolroer. `sperry-a2-autopilot.xml` (laatste wijziging 2022) modelleert de Sperry A-2 uit de jaren dertig, zoals in de Short S.23 vliegboot: per as een zuivere integrator met begrensde actuatorsnelheid, met trage standaardwaarden voor koers en hoogte.

## Waarom waardevol voor EL CARTEL
- Een vrachtpiloot heeft een "houd koers"-hulp nodig, en NPC-vliegtuigen en -boten moeten netjes naar een punt draaien. Deze cascade (koers, rolhoek, rolsnelheid, roer) met harde grenzen is het standaardpatroon, met werkende startgetallen die je in ons vliegmodel kunt proberen.
- De grenzen zijn het gevoel: maximaal 30° helling en ongeveer 10°/s rollen maakt een autopiloot rustig en geloofwaardig voor een zware vrachtkist, en de anti-windup-trigger voorkomt dat de regelaar doorschiet na een lange bocht.
- De Sperry-variant laat het "oude" karakter zien: geen proportionele term, alleen een traag kruipende correctie met snelheidsklep per as. Dat past bij een watervliegtuig uit een andere tijd, als we een retro-autopiloot met eigen persoonlijkheid willen.
- Er zit een stuurregel bij die op de grond de bocht ook naar het neuswiel stuurt (bij gewicht op de wielen); voor ons het idee om op het water hetzelfde naar het waterroer te sturen.

## Hoe te gebruiken
Alleen als patroon en meetlat: de opbouw (cascade, begrenzingen, windup) en de grootte-orde van de getallen zijn algemene regeltechniek en mag je zelf in JS schrijven. De XML zelf niet kopiëren: Autopilot.xml is LGPL-2.1 en Sperry is GPL-2+, wat in een gesloten spel niet past. Proef: dezelfde 90°-koerswijziging met onze eigen regelaar en kijken of hij binnen de grenzen blijft zonder overshoot.

## Links
- Koershouder: https://github.com/JSBSim-Team/jsbsim/blob/master/systems/Autopilot.xml
- Hoek tot koers (nodig als invoer): https://github.com/JSBSim-Team/jsbsim/blob/master/systems/GNCUtilities.xml
- Sperry A-2: https://github.com/JSBSim-Team/jsbsim/blob/master/systems/sperry-a2-autopilot.xml
- Verwant: [[notities/2026-12-03 JSBSim Twin Otter en drijver-hydrodynamica]], [[notities/2026-12-04 JSBSim FGLGear landingsgestel als veer en demper]], [[notities/2026-12-04 MouseFlight muis-aim zoals War Thunder]]

## Onzeker
- De getallen zijn afgesteld op JSBSim-vliegtuigen en hun eenheden; in ons model moeten ze opnieuw afgesteld worden. Kp 30 op de rolhoek is hoog en werkt alleen door de begrenzing erachter.
- In Autopilot.xml lijkt de verzadigingsvlag (`ap/roll-angle-saturation`) nergens bijgewerkt te worden: de deadband schrijft naar een andere eigenschap. De anti-windup werkt daardoor mogelijk alleen via aan/uit. Niet getest.
- Alleen de rolas (koers); hoogte- en snelheidshouders staan elders of in vliegtuigbestanden, niet bekeken.
- Het bestand uit 2015 is "klassiek": nog in master en in gebruik, maar niet recent herzien.
