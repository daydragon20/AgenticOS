"""Meet (of doet) ontdubbeling met hardlinks binnen een of meer mappen. Alleen bestanden >= 64 KB, alleen identieke inhoud (volledige SHA-256).
  python -I dedupe_map.py [--doe LOG] <map> [<map> ...]
Paden blijven bestaan; alleen de opslag wordt gedeeld. Bedoeld voor alleen-lezen materiaal (screenshots, renders)."""
import os, sys, hashlib, time, shutil, collections

args = sys.argv[1:]
doe = False
log = None
if args and args[0] == "--doe":
    doe = True; log = args[1]; args = args[2:]
mappen = args
MIN = 64 * 1024
per_grootte = collections.defaultdict(list)
n = 0
for m in mappen:
    for r, ds, fs in os.walk(m):
        ds[:] = [d for d in ds if not (os.path.islink(os.path.join(r, d)) or os.path.isjunction(os.path.join(r, d)))]
        for f in fs:
            p = os.path.join(r, f)
            try:
                st = os.stat(p)
            except OSError:
                continue
            if st.st_size >= MIN:
                per_grootte[st.st_size].append((p, st)); n += 1


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while True:
            b = f.read(8 * 1024 * 1024)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


vrij0 = shutil.disk_usage("C:/").free
winst = 0; gelinkt = 0; reeds = 0; fout = 0
for grootte, items in per_grootte.items():
    if len(items) < 2:
        continue
    per_hash = collections.defaultdict(list)
    for p, st in items:
        try:
            per_hash[sha(p)].append((p, st))
        except OSError:
            fout += 1
    for h, same in per_hash.items():
        if len(same) < 2:
            continue
        same.sort(key=lambda x: -x[1].st_nlink)
        keep, kst = same[0]
        for p, st in same[1:]:
            if (st.st_ino, st.st_dev) == (kst.st_ino, kst.st_dev):
                reeds += 1
                continue
            if doe:
                try:
                    tmp = p + ".hl_tmp"
                    os.link(keep, tmp)
                    os.replace(tmp, p)
                except Exception:
                    fout += 1
                    continue
            gelinkt += 1
            winst += st.st_size
vrij1 = shutil.disk_usage("C:/").free
print(f"{'DOEN' if doe else 'METEN'}: {n} bestanden >=64KB in {len(mappen)} mappen; te ontdubbelen {gelinkt} bestanden = {winst/1e9:.2f} GB; al gelinkt {reeds}; fouten {fout}")
print(f"vrij {vrij0/1e9:.2f} -> {vrij1/1e9:.2f} GB")
if doe:
    with open(log, "a", encoding="utf-8") as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M')} | ONTDUBBELD (hardlinks) {', '.join(mappen)} | {winst/1e9:.3f} GB | {gelinkt} identieke bestanden (sha256), paden blijven\n")
