#!/usr/bin/env python3
import os, sys, gzip, json


def measure_dir(target: str):
    rows = []
    if not os.path.exists(target):
        return {"files": [], "total_raw": 0, "total_gzip": 0}
    paths = [target] if os.path.isfile(target) else [
        os.path.join(r, fn) for r, _, fns in os.walk(target) for fn in sorted(fns)
    ]
    for fp in paths:
        data = open(fp, "rb").read()
        gz = len(gzip.compress(data, compresslevel=6))
        rows.append({"file": os.path.relpath(fp, target) if os.path.isdir(target) else os.path.basename(fp), "raw": len(data), "gzip": gz})
    return {
        "files": rows,
        "total_raw": sum(x["raw"] for x in rows),
        "total_gzip": sum(x["gzip"] for x in rows),
    }


def main():
    dist = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("INPUT_DIST_DIR", "dist")
    max_kb = float(os.environ.get("INPUT_MAX_GZIP_KB", "250"))
    rep = measure_dir(dist)
    gz_kb = round(rep["total_gzip"] / 1024.0, 2)
    if "GITHUB_OUTPUT" in os.environ:
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as out:
            out.write(f"total-gzip-kb={gz_kb}\n")
    if "GITHUB_STEP_SUMMARY" in os.environ:
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as sm:
            sm.write(f"### 📦 Bundle Budget Report (`{gz_kb} KB` / `{max_kb} KB` Gzip)\n")
            sm.write("| Asset | Raw Bytes | Gzip Bytes |\n| :--- | ---: | ---: |\n")
            for r in rep["files"][:25]:
                sm.write(f"| `{r['file']}` | {r['raw']} | {r['gzip']} |\n")
    print(json.dumps({"gzip_kb": gz_kb, "budget_kb": max_kb, "asset_count": len(rep["files"])}, indent=2))
    return 0 if gz_kb <= max_kb else 1


if __name__ == "__main__":
    sys.exit(main())
