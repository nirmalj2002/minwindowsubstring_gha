import random
import string
import time

import pytest

from minimum_window_substring import (
    min_window,
    _sliding_window,
    _indexed_positions_window,
    _choose_strategy,
)


def brute_force_min_window(s: str, t: str) -> str:
    if t == "":
        return ""
    if s == "" or len(t) > len(s):
        return ""
    from collections import Counter

    t_counts = Counter(t)
    n = len(s)
    best = None
    for i in range(n):
        need = t_counts.copy()
        remaining = len(t)
        for j in range(i, n):
            ch = s[j]
            if need.get(ch, 0) > 0:
                need[ch] -= 1
                remaining -= 1
                if remaining == 0:
                    cand = s[i : j + 1]
                    if best is None or len(cand) < len(best):
                        best = cand
                    break
    return best or ""


def test_examples():
    assert min_window("ADOBECODEBANC", "ABC") == "BANC"
    assert min_window("a", "aa") == ""


def test_empty_inputs():
    assert min_window("", "") == ""
    assert min_window("", "a") == ""
    assert min_window("abc", "") == ""


def test_t_longer_than_s():
    assert min_window("ab", "abc") == ""


def test_repeated_characters():
    s = "AAABBCAC"
    t = "AABC"
    # valid windows: AAABBCA (len 7), AABBCAC (len 7), minimal should be ABBCAC? check
    res = min_window(s, t)
    assert set(t) <= set(res)
    assert len(res) == len(brute_force_min_window(s, t))


def test_unicode_characters():
    s = "åß∂ƒ©˙∆˚¬…æœ"
    t = "œå…"
    res = min_window(s, t)
    assert set(t) <= set(res)
    assert len(res) == len(brute_force_min_window(s, t))


def test_internal_helpers_consistency_small_random():
    random.seed(123)
    alphabet = list("abcde")
    for _ in range(100):
        n = random.randint(0, 8)
        m = random.randint(0, 5)
        s = "".join(random.choice(alphabet) for _ in range(n))
        t = "".join(random.choice(alphabet) for _ in range(m))
        slide = _sliding_window(s, t)
        idx = _indexed_positions_window(s, t)
        brute = brute_force_min_window(s, t)
        assert len(slide) == len(brute)
        assert len(idx) == len(brute)


def test_dispatcher_prefers_sliding():
    # small inputs
    s = "abcdef"
    t = "bd"
    assert _choose_strategy(s, t) == "sliding"


def test_performance_large_input():
    # Ensure it runs within a reasonable bound.
    random.seed(42)
    n = 200_000
    alphabet = string.ascii_letters
    s = "".join(random.choice(alphabet) for _ in range(n))
    t = "AbC"
    start = time.time()
    res = min_window(s, t)
    elapsed = time.time() - start
    assert isinstance(res, str)
    # Should finish fast enough for CI; allow some slack.
    assert elapsed < 3.5
