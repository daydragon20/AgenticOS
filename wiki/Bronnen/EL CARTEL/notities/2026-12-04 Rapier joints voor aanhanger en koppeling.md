---
bron: https://rapier.rs/docs/user_guides/javascript/joints
datum: 2026-12-04
thema: 3 Voertuigen (boten en grondvoertuigen)
soort: techniek (documentatie van een bibliotheek)
licentie: Apache-2.0 (Rapier, LICENSE in dimforge/rapier nagekeken)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
De gids over gewrichten (joints) in de JavaScript-versie van Rapier, de physics-engine die al in een eerdere notitie staat voor de wielcontroller. Ze toont hoe je twee lichamen koppelt: vast, bolscharnier (spherical), scharnier rond één as (revolute) en schuif langs één as (prismatic), elk met motor en (voor de schuif) grenzen.

## Waarom waardevol voor EL CARTEL
- Grondvoertuigen op een vliegveld of haven trekken vaak iets: een bagagekar, een brandstofwagen, een aanhanger met vracht. Een trekhaak is hier een `JointData.spherical(anker1, anker2)` (vrij draaien rond het punt); `JointData.revolute(anker1, anker2, as)` is strakker en houdt de aanhanger in één vlak. De zoeker noemde revolute; spherical lijkt mij voor een trekhaak natuurlijker, revolute voor bijvoorbeeld een kantelbak of een deur.
- Motoren als PD-regelaar: `configureMotorPosition(doel, stijfheid, demping)` en `configureMotorVelocity(snelheid, demping)`. Bruikbaar voor een laadklep, een kraan of een slagboom.
- Grenzen op een schuif: `limitsEnabled` en `limits = [min, max]`, bijvoorbeeld [-2, 5], gemeten langs de as.
- Twee soorten gewrichten: `createImpulseJoint` (gewone beperkingen, kan bij een niet-convergerende solver uitrekken) en `createMultibodyJoint` (gereduceerde coördinaten, kan nooit loslaten). Voor een lange sleep van karretjes is het tweede de veiligere keuze.
- Rapier is onderhouden: monorepo dimforge/rapier, 6.179 sterren, laatste commit 10 oktober 2026.

## Hoe te gebruiken
Apache-2.0: de bibliotheek mag in het spel, licentietekst meeleveren. Het gedrag (hoe zwaar de aanhanger slingert, hoe stijf de koppeling is) blijft eigen afstelling; deze pagina is het gereedschap, geen voorbeeldvoertuig. Combineer met de wielcontroller uit de bestaande notitie: trekker en aanhanger elk een eigen voertuigcontroller, verbonden met één gewricht.

## Links
- Gids (JS): https://rapier.rs/docs/user_guides/javascript/joints
- Uitleg impulse tegenover multibody: https://rapier.rs/docs/user_guides/javascript/joint_constraints
- Repo: https://github.com/dimforge/rapier (map `bindings/typescript`)
- Verwant: [[2026-12-02 Rapier DynamicRayCastVehicleController]], [[2026-12-03 Voertuigfysica in three.js cannon-es Jolt en Rapier]], [[2026-12-03 JoltPhysics.js voertuig en drijfvermogen]]

## Onzeker
- De JS-pagina toont grenzen alleen voor de schuif; of revolute en spherical in JS ook hoekgrenzen hebben (nodig tegen een scharende aanhanger) staat er niet, en heb ik niet in de API nagekeken.
- De derde parameter van de 3D-prismatic in het voorbeeld is onduidelijk gelabeld.
- Niet getest: hoe stabiel een trekker-aanhanger met twee raycast-voertuigen en een gewricht is, moet een proef uitwijzen.

## Aanvulling 2026-12-05: touwgewricht en (nieuw) zachte lichamen
Nagekeken in de broncode van `dimforge/rapier` (de JS-bindings zitten nu in `bindings/typescript`; de oude repo `dimforge/rapier.js` is gearchiveerd).
- **Touwgewricht:** `JointData.rope(lengte, anker1, anker2)`. Het houdt twee lichamen hoogstens `lengte` uit elkaar en mag korter worden (slap touw); het werkt alleen als het strak staat, zonder vering. Bedoeld voor touwen, kabels, sleepkabels en grijphaken. Voor een sleeptouw tussen sleepboot en schip of een lier onder een vliegtuig is dit de eenvoudigste vorm. Wil je rek, dan is er `JointData.spring(rustlengte, stijfheid, demping, ...)`.
- **Zachte lichamen, nieuw in `@dimforge/rapier3d` 0.21.0 (24-09-2026, op Rapier 0.36):** `World.createSoftBody(SoftBodyDesc.rope(begin, eind, aantalDeeltjes))`, ook `cloth` en volumes. Een deeltje hang je aan een stijf lichaam met `softBody.attachParticle(i, lichaam)`, dus touw tussen haak en vracht. Er zijn twee solvers (`Constraints` en een experimentele FEM, aan in de npm-builds), en touwen of doeken kunnen scheuren (`tearSoftBody`, met een `SoftBodyTearEvent`). Er zitten demo's `softBodies` en `softTearing` in de testbed.
- Let op: 0.21.0 is brekend (`PhysicsPipeline.step` en `RigidBodySet.remove` krijgen de `SoftBodySet` mee). Laatste code-commit in de monorepo 10-10-2026, 6.199 sterren, Apache-2.0.
- Onzeker: niet zelf gedraaid; of een Rapier-touw de 1:100-massatest uit [[notities/2026-12-03 Touwen en wormen met punten en afstandsbeperking]] doorstaat zonder uit te rekken, moet een proef tonen. De zachte lichamen zijn twee maanden oud.
