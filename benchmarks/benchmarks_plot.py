import csv
import os
import sys

try:
    import matplotlib.pyplot as plt
except Exception as e:  # pragma: no cover
    print("matplotlib not available; skipping plotting.")
    sys.exit(0)


def read_results(path: str):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["len_s"] = int(row["len_s"])  # type: ignore
            row["len_t"] = int(row["len_t"])  # type: ignore
            row["mean_sec"] = float(row["mean_sec"])  # type: ignore
            row["stddev_sec"] = float(row["stddev_sec"])  # type: ignore
            rows.append(row)
    return rows


def plot(results):  # pragma: no cover - visualization helper
    # Group by (len_s, len_t)
    groups = {}
    for r in results:
        key = (r["len_s"], r["len_t"])  # type: ignore
        groups.setdefault(key, []).append(r)

    os.makedirs("benchmarks", exist_ok=True)

    for (n, m), rows in groups.items():
        rows = sorted(rows, key=lambda x: x["method"])  # type: ignore
        methods = [r["method"] for r in rows]
        means = [r["mean_sec"] for r in rows]
        errs = [r["stddev_sec"] for r in rows]

        plt.figure(figsize=(6, 4))
        bars = plt.bar(methods, means, yerr=errs, capsize=5)
        plt.ylabel("Mean time (s)")
        plt.title(f"len(s)={n}, len(t)={m}")
        for bar, mean in zip(bars, means):
            plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(), f"{mean:.3f}",
                     ha='center', va='bottom', fontsize=8)
        out = f"benchmarks/mean_time_lenS_{n}_lenT_{m}.png"
        plt.tight_layout()
        plt.savefig(out)
        plt.close()

    # Ratio plot (sliding/indexed) where available
    ratios = []
    for (n, m), rows in groups.items():
        d = {r["method"]: r for r in rows}
        if "sliding" in d and "indexed" in d:
            s = d["sliding"]["mean_sec"]
            i = d["indexed"]["mean_sec"]
            ratios.append(((n, m), s / i if i > 0 else float("inf")))

    if ratios:
        labels = [f"n={n},m={m}" for (n, m), _ in ratios]
        vals = [v for _, v in ratios]
        plt.figure(figsize=(8, 4))
        plt.bar(labels, vals)
        plt.ylabel("sliding / indexed (mean time ratio)")
        plt.xticks(rotation=30, ha='right')
        plt.tight_layout()
        plt.savefig("benchmarks/ratio_sliding_over_indexed.png")
        plt.close()


def main():  # pragma: no cover - thin wrapper
    here = os.path.dirname(__file__)
    path = os.path.join(here, "results.csv")
    if not os.path.exists(path):
        print("No results.csv found. Run benchmarks_run.py first.")
        sys.exit(0)
    results = read_results(path)
    plot(results)


if __name__ == "__main__":  # pragma: no cover
    main()
