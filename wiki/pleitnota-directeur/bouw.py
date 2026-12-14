#!/usr/bin/env python3
"""Bouwt het voorstel aan de directie uit voorstel-sjabloon.md + instellingen.json.

Gebruik:  python3 bouw.py
Resultaat: voorstel-aan-de-directie.md / .html / .pdf  (zelfde map)

Schooluren komen uit het schoolreglement 2026-2027 (punt 2.3):
aanwezig vanaf 8u20; einde 16u00 (maandag, dinsdag, donderdag, vrijdag) en 12u10 (woensdag).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

MAP = Path(__file__).resolve().parent
DAGEN = ["maandag", "dinsdag", "woensdag", "donderdag", "vrijdag"]
EINDE = {"maandag": (16, 0), "dinsdag": (16, 0), "woensdag": (12, 10), "donderdag": (16, 0), "vrijdag": (16, 0)}
STANDAARD_START = (8, 20)


def minuten(t):
    return t[0] * 60 + t[1]


def parse_uur(tekst):
    m = re.fullmatch(r"\s*(\d{1,2})\s*[u:.h]\s*(\d{2})\s*", tekst)
    if not m:
        sys.exit(f"STARTUUR '{tekst}' begrijp ik niet. Gebruik bv. 9u20.")
    return int(m.group(1)), int(m.group(2))


def fmt_duur(m):
    h, mm = divmod(m, 60)
    return f"{h}u{mm:02d}" if mm else f"{h}u"


def fmt_uur(t):
    return f"{t[0]}u{t[1]:02d}"


def main():
    cfg = json.loads((MAP / "instellingen.json").read_text(encoding="utf-8"))
    vrij = cfg["VRIJE_DAG"].strip().lower()
    if vrij not in DAGEN:
        sys.exit(f"VRIJE_DAG '{vrij}' moet een van {DAGEN} zijn.")
    checkin = cfg["CHECKIN_DAG"].strip().lower()
    if checkin not in DAGEN or checkin == vrij:
        sys.exit("CHECKIN_DAG moet een schooldag zijn die niet je vrije dag is.")
    start = parse_uur(cfg["STARTUUR"])

    rijen = ["| Dag | Nu (reglement) | Voorstel | Invulling |", "|---|---|---|---|"]
    totaal_nu = totaal_voorstel = 0
    for dag in DAGEN:
        einde = EINDE[dag]
        nu = minuten(einde) - minuten(STANDAARD_START)
        totaal_nu += nu
        nu_txt = f"{fmt_uur(STANDAARD_START)} – {fmt_uur(einde)}"
        if dag == vrij:
            voorstel_txt = "niet op school"
            invulling = "Leer- en werkervaring buiten school (projectdag, met toestemming)"
        else:
            duur = minuten(einde) - minuten(start)
            if duur <= 0:
                sys.exit(f"Met STARTUUR {cfg['STARTUUR']} blijft er op {dag} geen tijd over.")
            totaal_voorstel += duur
            voorstel_txt = f"{fmt_uur(start)} – {fmt_uur(einde)}"
            invulling = f"Studeren op school ({cfg['STUDIEPLEK']})"
            if dag == checkin:
                invulling += f"; wekelijks gesprek met {cfg['BEGELEIDER']}"
        rijen.append(f"| {dag.capitalize()} | {nu_txt} | {voorstel_txt} | {invulling} |")

    waarden = dict(cfg)
    waarden.update(
        WEEKTABEL="\n".join(rijen),
        UREN_NU=fmt_duur(totaal_nu),
        UREN_VOORSTEL=fmt_duur(totaal_voorstel),
        UREN_VERSCHIL=fmt_duur(totaal_nu - totaal_voorstel),
    )

    tekst = (MAP / "voorstel-sjabloon.md").read_text(encoding="utf-8")
    for sleutel, waarde in waarden.items():
        if sleutel.startswith("_"):
            continue
        tekst = tekst.replace("{{" + sleutel + "}}", str(waarde))
    over = sorted(set(re.findall(r"\{\{[A-Z_0-9]+\}\}", tekst)))
    if over:
        sys.exit(f"Onbekende plaatshouders in sjabloon: {over}")

    # alles met 'invullen' geel markeren
    tekst = re.sub(r"(\[[^\]\n]*invullen[^\]\n]*\])", r"<mark>\1</mark>", tekst)

    md = MAP / "voorstel-aan-de-directie.md"
    html = MAP / "voorstel-aan-de-directie.html"
    pdf = MAP / "voorstel-aan-de-directie.pdf"
    md.write_text(tekst, encoding="utf-8")

    subprocess.run(
        ["pandoc", str(md), "-f", "markdown", "-t", "html5", "-s", "--css", "stijl.css",
         "--embed-resources", "-o", str(html), "--metadata", "lang=nl"],
        check=True, cwd=MAP,
    )
    subprocess.run(["node", str(MAP / "naar-pdf.js"), str(html), str(pdf)], check=True)

    open_punten = re.findall(r"\[[^\]\n]*invullen[^\]\n]*\]", tekst)
    print(f"Klaar: {pdf.name}  |  aanwezig nu {fmt_duur(totaal_nu)} -> voorstel {fmt_duur(totaal_voorstel)} per week")
    if open_punten:
        print(f"\nNog in te vullen ({len(open_punten)}):")
        for p in dict.fromkeys(open_punten):
            print("  -", p)


if __name__ == "__main__":
    main()
