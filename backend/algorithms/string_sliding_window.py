"""
Sliding Window Pattern (Strings)
  Problem 1: Longest Substring Without Repeating Characters (LeetCode #3)
  Problem 2: Minimum Window Substring (LeetCode #76)
"""
from collections import Counter
from models.schemas import ArrayFrame

LONGEST_SUBSTRING_PSEUDOCODE = [
    "def lengthOfLongestSubstring(s: str) -> int:",
    "    left, max_len = 0, 0",
    "    seen = {}",
    "    for right in range(len(s)):",
    "        if s[right] in seen and seen[s[right]] >= left:",
    "            left = seen[s[right]] + 1",
    "        seen[s[right]] = right",
    "        max_len = max(max_len, right - left + 1)",
    "    return max_len",
]

def longest_substring_steps(s: str) -> list[ArrayFrame]:
    chars = list(s)
    frames: list[ArrayFrame] = []
    step = 0
    left = 0
    max_len = 0
    seen: dict[str, int] = {}

    frames.append(ArrayFrame(
        step=step, array=list(range(len(chars))),
        pointers={"left": 0, "right": 0},
        highlighted=[], swapped=None, window=None,
        explanation=f"Find longest substring without repeating chars in \"{s}\".",
        code_line=1, string_array=chars[:],
        extra={"maxLen": 0},
    ))

    for right in range(len(chars)):
        step += 1
        if chars[right] in seen and seen[chars[right]] >= left:
            left = seen[chars[right]] + 1
            frames.append(ArrayFrame(
                step=step, array=list(range(len(chars))),
                pointers={"left": left, "right": right},
                highlighted=[left, right], swapped=None,
                window=[left, right],
                explanation=f"'{chars[right]}' repeated. Move left to {left}.",
                code_line=5, string_array=chars[:],
                extra={"maxLen": max_len},
            ))
        else:
            frames.append(ArrayFrame(
                step=step, array=list(range(len(chars))),
                pointers={"left": left, "right": right},
                highlighted=list(range(left, right + 1)),
                swapped=None, window=[left, right],
                explanation=f"Add '{chars[right]}'. Window [{left}..{right}], len={right-left+1}.",
                code_line=6, string_array=chars[:],
                extra={"maxLen": max(max_len, right - left + 1)},
            ))
        seen[chars[right]] = right
        max_len = max(max_len, right - left + 1)

    step += 1
    frames.append(ArrayFrame(
        step=step, array=list(range(len(chars))),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"✅ Longest substring without repeating: length {max_len}.",
        code_line=8, string_array=chars[:],
        extra={"maxLen": max_len},
    ))
    return frames

MIN_WINDOW_SUBSTRING_PSEUDOCODE = [
    "def minWindow(s: str, t: str) -> str:",
    "    need = Counter(t)",
    "    missing = len(t)",
    "    left = start = end = 0",
    "    for right in range(len(s)):",
    "        if need[s[right]] > 0: missing -= 1",
    "        need[s[right]] -= 1",
    "        while missing == 0:",
    "            if not end or right - left + 1 < end - start:",
    "                start, end = left, right + 1",
    "            need[s[left]] += 1",
    "            if need[s[left]] > 0: missing += 1",
    "            left += 1",
    "    return s[start:end]",
]

def min_window_substring_steps(s: str, t: str) -> list[ArrayFrame]:
    chars = list(s)
    frames: list[ArrayFrame] = []
    step = 0
    need = Counter(t)
    missing = len(t)
    left = start = end = 0

    frames.append(ArrayFrame(
        step=step, array=list(range(len(chars))),
        pointers={"left": 0}, highlighted=[], swapped=None, window=None,
        explanation=f"Find min window in \"{s}\" containing all of \"{t}\".",
        code_line=1, string_array=chars[:],
        extra={"need": dict(need), "missing": missing},
    ))

    for right in range(len(s)):
        if need[s[right]] > 0:
            missing -= 1
        need[s[right]] -= 1
        step += 1
        frames.append(ArrayFrame(
            step=step, array=list(range(len(chars))),
            pointers={"left": left, "right": right},
            highlighted=list(range(left, right + 1)),
            swapped=None, window=[left, right],
            explanation=f"Process '{s[right]}'. missing={missing}.",
            code_line=6, string_array=chars[:],
            extra={"missing": missing},
        ))

        while missing == 0:
            if not end or right - left + 1 < end - start:
                start, end = left, right + 1
                step += 1
                frames.append(ArrayFrame(
                    step=step, array=list(range(len(chars))),
                    pointers={"left": left, "right": right},
                    highlighted=list(range(left, right + 1)),
                    swapped=None, window=[left, right],
                    explanation=f"✅ Valid window \"{s[start:end]}\" [{start}..{end-1}].",
                    code_line=9, string_array=chars[:],
                    extra={"bestWindow": s[start:end]},
                ))
            need[s[left]] += 1
            if need[s[left]] > 0:
                missing += 1
            left += 1

    step += 1
    result = s[start:end] if end else ""
    frames.append(ArrayFrame(
        step=step, array=list(range(len(chars))),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"✅ Minimum window: \"{result}\".",
        code_line=13, string_array=chars[:],
        extra={"result": result},
    ))
    return frames
