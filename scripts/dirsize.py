"""Read-only groottemeter. Gebruik: python -I dirsize.py <pad> [diepte] [min_MB]
Telt logische bytes, volgt geen symlinks/junctions, telt cloud-placeholders (OneDrive) niet mee."""
import os, sys, stat
from concurrent.futures import ThreadPoolExecutor

OFFLINE = 0x1000 | 0x400000 | 0x40000  # OFFLINE | RECALL_ON_DATA_ACCESS | RECALL_ON_OPEN
sizes = {}
counts = {}
errors = []


def walk(path, depth, maxdepth):
    total = 0
    nfiles = 0
    try:
        it = os.scandir(path)
    except OSError as e:
        errors.append((path, str(e)[:60]))
        return 0, 0
    with it:
        for e in it:
            try:
                if e.is_symlink() or e.is_junction():
                    continue
                if e.is_dir(follow_symlinks=False):
                    s, n = walk(e.path, depth + 1, maxdepth)
                    total += s
                    nfiles += n
                else:
                    st = e.stat(follow_symlinks=False)
                    if getattr(st, "st_file_attributes", 0) & OFFLINE:
                        continue
                    total += st.st_size
                    nfiles += 1
            except OSError as ex:
                errors.append((e.path, str(ex)[:60]))
    if depth <= maxdepth:
        sizes[path] = total
        counts[path] = nfiles
    return total, nfiles


def main():
    root = sys.argv[1]
    maxdepth = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    minmb = float(sys.argv[3]) if len(sys.argv) > 3 else 50
    base = root.rstrip("\\/").count(os.sep)
    kids = []
    loose = 0
    with os.scandir(root) as it:
        for e in it:
            try:
                if e.is_symlink() or e.is_junction():
                    continue
                if e.is_dir(follow_symlinks=False):
                    kids.append(e.path)
                else:
                    st = e.stat(follow_symlinks=False)
                    if not (getattr(st, "st_file_attributes", 0) & OFFLINE):
                        loose += st.st_size
            except OSError:
                pass
    # depth is relatief aan root: kinderen = diepte 1
    def job(p):
        walk(p, 1, maxdepth)
    with ThreadPoolExecutor(max_workers=16) as ex:
        list(ex.map(job, kids))
    total = loose + sum(sizes[k] for k in kids if k in sizes)
    print(f"ROOT {root}  totaal={total/1e9:.2f} GB  losse bestanden={loose/1e6:.0f} MB  fouten={len(errors)}")
    rows = sorted(sizes.items(), key=lambda kv: -kv[1])
    for p, s in rows:
        if s >= minmb * 1e6:
            rel = p[len(root.rstrip('\\/')) + 1:]
            d = rel.count(os.sep)
            print(f"{s/1e9:8.2f} GB  {counts[p]:>8} bst  {'  '*d}{rel}")


if __name__ == "__main__":
    main()
