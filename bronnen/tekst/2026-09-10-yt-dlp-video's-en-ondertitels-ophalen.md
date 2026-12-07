---
soort: tekst
datum: 2026-09-10
titel: "yt-dlp - video's en ondertitels ophalen"
herkomst: door Nathan zelf gegeven
tags: [bron, tekst]
---

# yt-dlp - video's en ondertitels ophalen
yt-dlp haalt video's en (automatische) ondertitels op. Geinstalleerd 10-09-2026 met
  python -m pip install yt-dlp

ZOEKEN ZONDER URL:
  yt-dlp --flat-playlist --print "%(title)s || %(duration)s s || %(id)s" "ytsearch12:<term>"

DE VALKUIL, gemeten: vraag ondertitels in een APARTE aanroep. In een gecombineerde aanroep
gaf YouTube 429 (Too Many Requests) op de tweede ondertiteltaal, waarna yt-dlp stopte
VOORDAT de video begonnen was. Een bijzaak mag de hoofdzaak niet laten mislukken. Vraag ook
maar een taal: elke extra taal is een extra verzoek.

Video leesbaar maken voor een agent (frames op scenewissel + contactbladen + ondertitels):
  C:\Dev\3D_PIPELINE\Tools\video_kijk.py <url> --naam <map> [--drempel 0.25]
