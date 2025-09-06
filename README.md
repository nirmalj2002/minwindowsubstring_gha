# minwindowsubstring_gha
Solution for Calculating Min Windows SubString using Github Copilot Agent

# Minimum Window Substring (Python 3.11)

A clean, well-tested implementation of the Minimum Window Substring problem with two strategies and an automatic dispatcher, plus tests, micro-benchmarks, and plotting helpers.

## Problem
Given strings `s` and `t`, return the minimum-length substring of `s` that contains all characters of `t` with correct multiplicities. If no such substring exists, return `""`.

Examples:
- `s = "ADOBECODEBANC"`, `t = "ABC"` → `"BANC"`
- `s = "a"`, `t = "aa"` → `""`

## Algorithms
We provide two strategies and a simple dispatcher to choose between them:

1) Sliding Window (primary)
- Standard two-pointer approach with `Counter` for `t` and a window counter.
- Maintain a `formed` count of how many required characters meet their target multiplicity.
- Complexity: O(|s| + |t|) time, O(U) extra space (U = unique chars involved).
- This is the default and is optimal for most inputs.

2) Indexed Positions (fallback)
- Build a filtered view of `s` keeping only indices-chars for characters present in `t`, then run a sliding window over this filtered list. This skips irrelevant characters.
- Good when `|s|` is very large and `|t|` is very small and the alphabet is large.
- Complexity: O(|s| + F) to build the filtered list where F is the number of hits, then O(F) sliding. In practice, often faster when F << |s|.

### Dispatcher heuristic
The dispatcher uses Sliding Window unless both conditions hold:
- `len(s) >= 100_000` and `len(t) <= 10`

You can tweak these thresholds in `minimum_window_substring.py` by editing `_S_HUGE_THRESHOLD` and `_T_SMALL_THRESHOLD`.

## Files
- `minimum_window_substring.py` — Implementation. Public `min_window(s, t)`. Internal helpers `_sliding_window`, `_indexed_positions_window`, `_choose_strategy`.
- `test_minimum_window_substring.py` — pytest tests, including brute-force validator and randomized checks.
- `benchmarks/benchmarks_run.py` — run micro-benchmarks; writes `benchmarks/results.csv` and prints a summary.
- `benchmarks/benchmarks_plot.py` — optional plotting helper to visualize benchmark results. If `matplotlib` is not installed, it gracefully exits without error.
- `requirements.txt` — test/coverage tools and optional plotting.

## Install and run

```powershell
pip install -r requirements.txt
pytest -q
coverage run --source=minimum_window_substring -m pytest && coverage report -m
python benchmarks/benchmarks_run.py
python -m benchmarks.benchmarks_plot  # or: python benchmarks/benchmarks_plot.py
```

Benchmark PNGs are saved under `benchmarks/`, e.g. `benchmarks/mean_time_lenS_100000_lenT_5.png` and a ratio plot `benchmarks/ratio_sliding_over_indexed.png`.

## Behavior and edge cases
- If `t` is empty → return `""` (by convention in this repo).
- If `s` is empty and `t` non-empty → `""`.
- If `len(t) > len(s)` → `""`.
- Works with any Unicode characters; case-sensitive.
- If multiple minimal windows exist, any one may be returned.

## Notes on performance
- The sliding window is O(|s| + |t|) with small constants; we avoid heavy allocations inside tight loops.
- The indexed positions method reduces work by skipping characters not in `t`. It builds a filtered list once and slides over it. This helps when `|s|` is huge and `t` is tiny.

## Tweaking thresholds
- Open `minimum_window_substring.py` and adjust `_S_HUGE_THRESHOLD` and `_T_SMALL_THRESHOLD` to fit your workload.

## Quick manual run

```powershell
python -m minimum_window_substring "ADOBECODEBANC" "ABC"
```
