---
soort: overzicht
bijgewerkt: 2026-10-09 04:03
tags: [bron, overzicht, bronnenmachine]
---

# Bronnen

Wat de bronnenmachine binnenhaalt, per platform. Elk getal hieronder is geteld op het moment dat deze pagina geschreven werd -- niet onthouden.

Bijwerken: `python Tools/bronnenoverzicht.py`

| platform | bronnen | geoogst | wacht nog | laatste ronde |
|---|---|---|---|---|
| **YouTube** | 4 kanalen | 1835 van 1836 video's (99.9%) | 1 | 09-10-2026 04:03 |
| **Links uit video's** | 269 links | 7 uitgelezen | 262 | 07-10-2026 04:02 |
| **Webpagina's (skills.sh e.d.)** | 8 in de vault | 8 | 0 | 10-09-2026 23:04 |
| **Eigen notities** | 9 in de vault | 9 | 0 | 10-09-2026 19:19 |
| **Reddit** | 0 | 0 | wacht op sleutel | -- |
| **TikTok** | 0 | 0 | keuze aan Nathan | -- |

## YouTube -- per kanaal

| kanaal | video's | geoogst | overgeslagen | mislukt | wacht | % | tekst |
|---|---|---|---|---|---|---|---|
| [Alex Hormozi](https://www.youtube.com/results?search_query=Alex+Hormozi) | 524 | 517 | 7 | 0 | 0 | 100.0% | 15.3 MB |
| [Iman Gadzhi](https://www.youtube.com/results?search_query=Iman+Gadzhi) | 488 | 458 | 30 | 0 | 0 | 100.0% | 8.3 MB |
| [Dan Martell](https://www.youtube.com/results?search_query=Dan+Martell) | 759 | 758 | 1 | 0 | 0 | 100.0% | 13.4 MB |
| [Pat Simmons](https://www.youtube.com/results?search_query=Pat+Simmons) | 65 | 64 | 0 | 0 | 1 | 98.5% | 1.7 MB |

Ondertitels komen gratis van YouTube zelf (`yt-dlp --write-auto-subs`); er wordt niets getranscribeerd zolang die er zijn, en er gaat geen enkele token in het oogsten.

## Wat eruit gedestilleerd is

| tak | stukken | laatst bijgewerkt |
|---|---|---|
| `actueel` | 192 | 02-10-2026 04:05 |
| `bouwen` | 78 | 26-09-2026 04:04 |
| `business` | 250 | 02-10-2026 04:07 |

> Destilleren staat op slot tot Nathan het opheft (opdracht o-426). De rekensom eronder is wel achterhaald: hij ging uit van 37 uur op Groq, maar Groq is uit de keten en het eigen model draait. Gemeten 12-09-2026: 51 seconden per video, dus 16,9 uur voor de 1.193 open video's -- ruim twee nachten, en gratis. Oogsten mag al wel: dat kost niets.

## Links uit de videobeschrijvingen

| host | links | uitgelezen |
|---|---|---|
| `aiformortals.co` | 17 | 1 |
| `hubs.la` | 17 | 0 |
| `github.com` | 15 | 6 |
| `growyouragency.com` | 13 | 0 |
| `soundcloud.com` | 8 | 0 |
| `danmartell.com` | 8 | 0 |
| `docs.google.com` | 6 | 0 |
| `saasacademy.com` | 6 | 0 |
| `manus.im` | 4 | 0 |
| `claude.ai` | 3 | 0 |
| `chatgpt.com` | 3 | 0 |
| `precision.co` | 3 | 0 |

Sponsorlinks, affiliate-adressen en sociale profielen worden er uitgefilterd; wat overblijft krijgt de video als herkomst mee.

## Voorgestelde bronnen

Zie [[kanaalvoorstellen]]. Nu open: 6.

- **Russell Brunson** -- komt in 2 verschillende video's terug (voorgesteld)
- **miljardair-mentor** -- komt in 2 verschillende video's terug (voorgesteld)
- **Bridgemind** -- genoemd met een kanaal op X/Twitter (voorgesteld)
- **Dylan Sana** -- genoemd met een kanaal op X/Twitter (voorgesteld)
- **Talks Dudes** -- genoemd met een kanaal op YouTube (voorgesteld)
- **hustle** -- genoemd met een kanaal op YouTube (voorgesteld)

## Hoe de machine draait

- de wachtrij staat in `brein/wachtrij.sqlite` en onthoudt per video waar hij was; afbreken kost hoogstens een video
- elke nacht om 04:00 haalt `nachtoogst.py` er 200 op
- stand opvragen: `python Tools/bronnenmachine.py`
- handmatig doorwerken: `python Tools/bronnenmachine.py --oogst --max 100`

