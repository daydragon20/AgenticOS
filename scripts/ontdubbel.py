"""Vervangt een duplicaat door een hardlink naar het origineel, na volledige SHA-256-vergelijking.
Gebruik: python -I ontdubbel.py <logbestand> <origineel> <duplicaat> [<origineel> <duplicaat> ...]
Beide paden blijven bestaan en werken; er staat nog maar een exemplaar op schijf. Atomair: link naar tijdelijke naam, dan os.replace."""
import os, sys, hashlib, time, shutil


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while True:
            b = f.read(16 * 1024 * 1024)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def main():
    log = sys.argv[1]
    args = sys.argv[2:]
    vrij0 = shutil.disk_usage("C:/").free
    for i in range(0, len(args), 2):
        orig, dup = args[i], args[i + 1]
        so, sd = os.stat(orig), os.stat(dup)
        if (so.st_ino, so.st_dev) == (sd.st_ino, sd.st_dev):
            print(f"al dezelfde data (hardlink): {dup}")
            continue
        if so.st_size != sd.st_size:
            print(f"WEIGER (grootte verschilt): {dup}")
            continue
        ho, hd = sha(orig), sha(dup)
        if ho != hd:
            print(f"WEIGER (hash verschilt): {dup}")
            continue
        tmp = dup + ".hl_tmp"
        try:
            os.link(orig, tmp)
            os.replace(tmp, dup)
        except Exception as e:
            try:
                if os.path.exists(tmp):
                    os.remove(tmp)
            except OSError:
                pass
            print(f"FOUT bij {dup}: {e}")
            continue
        n = os.stat(dup).st_nlink
        with open(log, "a", encoding="utf-8") as f:
            f.write(f"{time.strftime('%Y-%m-%d %H:%M')} | ONTDUBBELD {dup} -> hardlink naar {orig} | {sd.st_size/1e9:.3f} GB | sha256={ho[:16]} | beide paden blijven werken\n")
        print(f"ontdubbeld ({sd.st_size/1e9:.2f} GB, links={n}, sha256={ho[:12]}): {dup}")
    vrij1 = shutil.disk_usage("C:/").free
    print(f"vrij {vrij0/1e9:.2f} -> {vrij1/1e9:.2f} GB (+{(vrij1-vrij0)/1e9:.2f})")


if __name__ == "__main__":
    main()
