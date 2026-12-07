r"""Transcript en beschrijving van YouTube-video's, zonder login en zonder tokens.
python -I yt.py <id> [<id> ...]   -> %TEMP%\kijkers-yt\<id>.txt ; print per video ok, leeg of fout."""
import json, os, re, subprocess, sys, tempfile, glob, textwrap
OUT = os.path.join(tempfile.gettempdir(), "kijkers-yt"); os.makedirs(OUT, exist_ok=True)
MAX = 250000
for vid in sys.argv[1:]:
    if not re.fullmatch(r"[\w-]{11}", vid): print("fout", vid, "geen geldig id"); continue
    txt = os.path.join(OUT, vid + ".txt")
    if os.path.exists(txt): print("ok", vid, "(stond er al)"); continue
    base = os.path.join(OUT, vid)
    r = subprocess.run(["yt-dlp", "--no-update", "-i", "--skip-download", "--write-subs", "--write-auto-subs",
                        "--sub-langs", "en-orig,en,nl-orig,nl", "--sub-format", "vtt", "--write-info-json", "-o", base,
                        "https://www.youtube.com/watch?v=" + vid], capture_output=True, text=True, encoding="utf8", errors="replace", timeout=240)
    info = {}
    try: info = json.load(open(base + ".info.json", encoding="utf8"))
    except Exception: pass
    subs = sorted(glob.glob(base + ".*.vtt"), key=lambda p: (0 if "orig" in p else 1))
    regels = []
    if subs:
        for l in open(subs[0], encoding="utf8", errors="replace"):
            l = re.sub(r"<[^>]+>", "", l).strip()
            if not l or "-->" in l or l.startswith(("WEBVTT", "Kind:", "Language:")) or (regels and regels[-1] == l): continue
            regels.append(l)
    t = " ".join(regels)
    if info or t:
        with open(txt, "w", encoding="utf8") as f:
            f.write(f"URL: https://www.youtube.com/watch?v={vid}\nTITEL: {info.get('title')}\nKANAAL: {info.get('channel')}\nDATUM: {info.get('upload_date')}\nDUUR: {info.get('duration_string')}\n\nBESCHRIJVING:\n{(info.get('description') or '')[:3000]}\n\nTRANSCRIPT ({len(t)} tekens{', ingekort' if len(t) > MAX else ''}):\n{textwrap.fill(t[:MAX], 400)}\n")
        fout429 = not t and "429" in (r.stderr or "")  # ondertitels bestaan, maar YouTube remt af: later opnieuw
        print("ok" if t else "fout-429" if fout429 else "leeg", vid, len(t), (info.get("title") or "")[:60].encode("ascii", "ignore").decode())
    else: print("fout", vid, (r.stderr or "").strip()[-160:].encode("ascii", "ignore").decode())
    for p in glob.glob(base + ".*"):
        if not p.endswith(".txt"): os.remove(p)
