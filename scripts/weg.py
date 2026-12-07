"""Veilige verwijderaar. Gebruik:
  python -I weg.py --log <logbestand> --reden "<tekst>" --onder <prefix> [--onder <prefix2>] [--doe] <pad> [<pad> ...]
Zonder --doe: alleen meten. Weigert paden buiten de --onder-prefixen en de prefixen zelf. Volgt geen junctions/symlinks."""
import os, sys, shutil, stat, time, argparse


def ext(p):
    p = os.path.abspath(p)
    return p if p.startswith("\\\\?\\") else "\\\\?\\" + p


def grootte(p):
    tot = n = 0
    if os.path.islink(p) or (hasattr(os.path, "isjunction") and os.path.isjunction(p)):
        return 0, 0
    if os.path.isfile(p):
        return os.path.getsize(p), 1
    for r, ds, fs in os.walk(ext(p)):
        ds[:] = [d for d in ds if not (os.path.islink(os.path.join(r, d)) or os.path.isjunction(os.path.join(r, d)))]
        for f in fs:
            try:
                tot += os.path.getsize(os.path.join(r, f)); n += 1
            except OSError:
                pass
    return tot, n


def _onerror(func, path, exc):
    try:
        os.chmod(path, stat.S_IWRITE)
        func(path)
    except Exception:
        pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", required=True)
    ap.add_argument("--reden", default="")
    ap.add_argument("--onder", action="append", required=True)
    ap.add_argument("--doe", action="store_true")
    ap.add_argument("paden", nargs="+")
    a = ap.parse_args()
    onder = [os.path.abspath(o).rstrip("\\").lower() + "\\" for o in a.onder]
    vrij0 = shutil.disk_usage("C:/").free
    totaal = 0
    for raw in a.paden:
        p = os.path.abspath(raw)
        if not any(p.lower().startswith(o) for o in onder):
            print(f"WEIGER (buiten toegestane map): {p}")
            continue
        if not os.path.lexists(p):
            print(f"ontbreekt: {p}")
            continue
        b, n = grootte(p)
        if a.doe:
            try:
                if os.path.islink(p) or os.path.isjunction(p):
                    os.rmdir(p) if os.path.isdir(p) else os.remove(p)
                elif os.path.isdir(p):
                    shutil.rmtree(ext(p), onerror=_onerror)
                else:
                    try:
                        os.remove(ext(p))
                    except PermissionError:
                        os.chmod(ext(p), stat.S_IWRITE); os.remove(ext(p))
            except Exception as e:
                print(f"FOUT bij {p}: {e}")
                continue
            rest = os.path.lexists(p)
            with open(a.log, "a", encoding="utf-8") as f:
                f.write(f"{time.strftime('%Y-%m-%d %H:%M')} | {p} | {b/1e9:.3f} GB | {n} bestanden | {a.reden} | {'DEELS' if rest else 'weg'}\n")
            print(f"{'DEELS WEG' if rest else 'weg'}: {b/1e9:7.3f} GB  {n:>7} bst  {p}")
        else:
            print(f"zou weg: {b/1e9:7.3f} GB  {n:>7} bst  {p}")
        totaal += b
    vrij1 = shutil.disk_usage("C:/").free
    print(f"totaal {totaal/1e9:.3f} GB; vrij {vrij0/1e9:.2f} -> {vrij1/1e9:.2f} GB (+{(vrij1-vrij0)/1e9:.2f})")


if __name__ == "__main__":
    main()
