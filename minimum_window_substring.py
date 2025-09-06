"""
Minimum Window Substring — Python 3.11 implementation with a strategy dispatcher.

Public API
---------
min_window(s: str, t: str) -> str

Internal helpers (importable in tests)
--------------------------------------
_sliding_window(s: str, t: str) -> str
_indexed_positions_window(s: str, t: str) -> str
_choose_strategy(s: str, t: str) -> str

Behavior
--------
- If t is empty, returns "".
- If s is empty and t is non-empty, or len(t) > len(s), returns "".
"""
from __future__ import annotations

from collections import Counter, defaultdict
from typing import Dict, List, Tuple

# Heuristic thresholds for dispatcher
_T_SMALL_THRESHOLD = 10
_S_HUGE_THRESHOLD = 100_000


def _choose_strategy(s: str, t: str) -> str:
    """Return 'indexed' or 'sliding' based on simple heuristics.

    Heuristic: Use 'indexed' if s is very large and t is very small.
    This tends to help when the alphabet is large and most characters are irrelevant.
    """
    n = len(s)
    m = len(t)
    if n >= _S_HUGE_THRESHOLD and m <= _T_SMALL_THRESHOLD:
        return "indexed"
    return "sliding"


def min_window(s: str, t: str) -> str:
    """Return the minimum window in s which contains all the characters of t.

    If no such window exists, return "". Case-sensitive, multiplicity-aware.
    """
    # Early exits
    if t == "":
        return ""
    if s == "" or len(t) > len(s):
        return ""

    strategy = _choose_strategy(s, t)
    if strategy == "indexed":
        return _indexed_positions_window(s, t)
    return _sliding_window(s, t)


def _sliding_window(s: str, t: str) -> str:
    """Optimized two-pointer sliding-window over the original string.

    Complexity: O(|s| + |t|) time, O(U) space where U is number of unique chars in t/window.
    """
    if t == "":
        return ""
    if s == "" or len(t) > len(s):
        return ""

    t_counts: Dict[str, int] = Counter(t)
    required = len(t_counts)
    formed = 0

    window_counts: Dict[str, int] = defaultdict(int)

    l = 0
    best_len = float("inf")
    best_l = 0
    best_r = 0

    for r, ch in enumerate(s):
        if ch in t_counts:
            cnt = window_counts[ch] + 1
            window_counts[ch] = cnt
            if cnt == t_counts[ch]:
                formed += 1

        # Try to shrink while valid
        while formed == required and l <= r:
            # Update best
            wlen = r - l + 1
            if wlen < best_len:
                best_len = wlen
                best_l = l
                best_r = r

            # Pop from left
            ch_l = s[l]
            if ch_l in t_counts:
                cnt_l = window_counts[ch_l] - 1
                window_counts[ch_l] = cnt_l
                if cnt_l < t_counts[ch_l]:
                    formed -= 1
            l += 1

    return s[best_l : best_r + 1] if best_len != float("inf") else ""


def _indexed_positions_window(s: str, t: str) -> str:
    """Indexed positions technique.

    Build a filtered view of s that includes only characters present in t
    along with their indices. Run a sliding window over this filtered list.

    This reduces per-iteration work when |t| is small and most characters in s
    are irrelevant, which is common for large alphabets.
    """
    if t == "":
        return ""
    if s == "" or len(t) > len(s):
        return ""

    t_counts: Dict[str, int] = Counter(t)
    required = len(t_counts)

    # Build filtered list of (index, char) for chars in t
    filtered: List[Tuple[int, str]] = []
    append = filtered.append
    t_keys = set(t_counts.keys())
    for i, ch in enumerate(s):
        if ch in t_keys:
            append((i, ch))

    if not filtered:
        return ""

    window_counts: Dict[str, int] = defaultdict(int)
    formed = 0

    best_len = float("inf")
    best_l = 0
    best_r = 0

    l = 0
    for r in range(len(filtered)):
        idx_r, ch_r = filtered[r]
        cnt_r = window_counts[ch_r] + 1
        window_counts[ch_r] = cnt_r
        if cnt_r == t_counts[ch_r]:
            formed += 1

        while formed == required and l <= r:
            idx_l, ch_l = filtered[l]
            wlen = idx_r - idx_l + 1
            if wlen < best_len:
                best_len = wlen
                best_l = idx_l
                best_r = idx_r

            cnt_l2 = window_counts[ch_l] - 1
            window_counts[ch_l] = cnt_l2
            if cnt_l2 < t_counts[ch_l]:
                formed -= 1
            l += 1

    return s[best_l : best_r + 1] if best_len != float("inf") else ""


if __name__ == "__main__":  # pragma: no cover - manual run helper
    # Simple manual run helper
    import sys

    if len(sys.argv) == 3:
        print(min_window(sys.argv[1], sys.argv[2]))
    else:
        print("Usage: python -m minimum_window_substring <s> <t>")
        print("Example: python -m minimum_window_substring ADOBECODEBANC ABC")
