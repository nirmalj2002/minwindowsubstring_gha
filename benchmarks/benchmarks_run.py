import csv
import os
import random
import statistics
import string
import sys
import time
from typing import Callable, List, Tuple

# Ensure project root is importable when running as a file
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from minimum_window_substring import _sliding_window, _indexed_positions_window


def timed(func: Callable[[str, str], str], s: str, t: str, reps: int) -> Tuple[float, float]:
    times: List[float] = []
    for _ in range(reps):
        start = time.perf_counter()
        _ = func(s, t)
        times.append(time.perf_counter() - start)
    return statistics.mean(times), (statistics.pstdev(times) if len(times) > 1 else 0.0)


def make_input(n: int, m: int, alphabet: str) -> Tuple[str, str]:
    random.seed(42)
    s = "".join(random.choice(alphabet) for _ in range(n))
    t = "".join(random.choice(alphabet) for _ in range(m))
    return s, t


def main():
    configs = [
        (1_000, 3),
        (10_000, 5),
        (100_000, 5),
    ]
    reps = 7
    alphabet = string.ascii_letters + string.digits

    rows = [("method", "len_s", "len_t", "mean_sec", "stddev_sec")]

    for n, m in configs:
        s, t = make_input(n, m, alphabet)
        mean_sw, std_sw = timed(_sliding_window, s, t, reps)
        rows.append(("sliding", n, m, mean_sw, std_sw))

        mean_ix, std_ix = timed(_indexed_positions_window, s, t, reps)
        rows.append(("indexed", n, m, mean_ix, std_ix))

    out_csv = "benchmarks/results.csv"
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

    print("Benchmark summary (mean ± stddev sec):")
    for r in rows[1:]:
        print(f"{r[0]:7s}  n={r[1]:>7}  m={r[2]:>4}  {r[3]:.6f} ± {r[4]:.6f}")

if __name__ == "__main__":
    main()
