"""
Hashing / Frequency Count Pattern (Strings)
  Problem 1: Valid Anagram (LeetCode #242)
  Problem 2: Group Anagrams (LeetCode #49)
"""
from collections import Counter
from models.schemas import ArrayFrame

VALID_ANAGRAM_PSEUDOCODE = [
    "def isAnagram(s: str, t: str) -> bool:",
    "    if len(s) != len(t): return False",
    "    count = {}",
    "    for c in s: count[c] = count.get(c, 0) + 1",
    "    for c in t:",
    "        if c not in count or count[c] == 0: return False",
    "        count[c] -= 1",
    "    return True",
]

def valid_anagram_steps(s: str, t: str) -> list[ArrayFrame]:
    chars_s = list(s)
    chars_t = list(t)
    all_chars = chars_s + ['|'] + chars_t
    frames: list[ArrayFrame] = []
    step = 0
    count: dict[str, int] = {}

    frames.append(ArrayFrame(
        step=step, array=list(range(len(all_chars))),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"Check if \"{t}\" is anagram of \"{s}\". Build frequency map from s.",
        code_line=1, string_array=all_chars[:],
        extra={"count": {}},
    ))

    if len(s) != len(t):
        step += 1
        frames.append(ArrayFrame(
            step=step, array=list(range(len(all_chars))),
            pointers={}, highlighted=[], swapped=None, window=None,
            explanation=f"❌ Lengths differ: {len(s)} vs {len(t)}. Not anagram.",
            code_line=1, string_array=all_chars[:],
        ))
        return frames

    # Build count from s
    for i, c in enumerate(s):
        count[c] = count.get(c, 0) + 1
        step += 1
        frames.append(ArrayFrame(
            step=step, array=list(range(len(all_chars))),
            pointers={"i": i}, highlighted=[i],
            swapped=None, window=None,
            explanation=f"Count '{c}': {count[c]}.",
            code_line=3, string_array=all_chars[:],
            extra={"count": dict(count)},
        ))

    # Check against t
    offset = len(s) + 1
    for i, c in enumerate(t):
        step += 1
        if c not in count or count[c] == 0:
            frames.append(ArrayFrame(
                step=step, array=list(range(len(all_chars))),
                pointers={"i": offset + i},
                highlighted=[offset + i], swapped=None, window=None,
                explanation=f"❌ '{c}' not available. Not anagram!",
                code_line=5, string_array=all_chars[:],
                extra={"count": dict(count)},
            ))
            return frames
        count[c] -= 1
        frames.append(ArrayFrame(
            step=step, array=list(range(len(all_chars))),
            pointers={"i": offset + i},
            highlighted=[offset + i], swapped=None, window=None,
            explanation=f"Use '{c}': count['{c}']={count[c]}.",
            code_line=6, string_array=all_chars[:],
            extra={"count": dict(count)},
        ))

    step += 1
    frames.append(ArrayFrame(
        step=step, array=list(range(len(all_chars))),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"✅ \"{t}\" is an anagram of \"{s}\"!",
        code_line=7, string_array=all_chars[:],
    ))
    return frames

GROUP_ANAGRAMS_PSEUDOCODE = [
    "def groupAnagrams(strs: list[str]) -> list[list[str]]:",
    "    groups = {}",
    "    for s in strs:",
    "        key = ''.join(sorted(s))",
    "        groups.setdefault(key, []).append(s)",
    "    return list(groups.values())",
]

def group_anagrams_steps(words: list[str]) -> list[ArrayFrame]:
    frames: list[ArrayFrame] = []
    step = 0
    groups: dict[str, list[str]] = {}
    all_chars = list(' '.join(words))

    frames.append(ArrayFrame(
        step=step, array=list(range(len(all_chars))),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"Group anagrams from: {words}.",
        code_line=1, string_array=all_chars[:],
        extra={"groups": {}},
    ))

    for w in words:
        key = ''.join(sorted(w))
        groups.setdefault(key, []).append(w)
        step += 1
        frames.append(ArrayFrame(
            step=step, array=list(range(len(all_chars))),
            pointers={}, highlighted=[], swapped=None, window=None,
            explanation=f"\"{w}\" -> sorted key \"{key}\". Group: {groups[key]}.",
            code_line=4, string_array=all_chars[:],
            extra={"groups": dict(groups)},
        ))

    step += 1
    result = list(groups.values())
    frames.append(ArrayFrame(
        step=step, array=list(range(len(all_chars))),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"✅ Grouped anagrams: {result}.",
        code_line=5, string_array=all_chars[:],
        extra={"groups": dict(groups), "result": result},
    ))
    return frames
