"""
Expand Around Center Pattern (Strings)
  Problem: Longest Palindromic Substring (LeetCode #5)
"""
from models.schemas import ArrayFrame

LONGEST_PALINDROMIC_PSEUDOCODE = [
    "def longestPalindrome(s: str) -> str:",
    "    start, max_len = 0, 1",
    "    def expand(l, r):",
    "        while l >= 0 and r < len(s) and s[l] == s[r]:",
    "            l -= 1; r += 1",
    "        return l + 1, r - l - 1",
    "    for i in range(len(s)):",
    "        # Odd length",
    "        s1, l1 = expand(i, i)",
    "        # Even length",
    "        s2, l2 = expand(i, i + 1)",
    "        if max(l1, l2) > max_len:",
    "            start, max_len = (s1, l1) if l1 >= l2 else (s2, l2)",
    "    return s[start:start+max_len]",
]

def longest_palindromic_steps(s: str) -> list[ArrayFrame]:
    chars = list(s)
    n = len(chars)
    frames: list[ArrayFrame] = []
    step = 0
    best_start, best_len = 0, 1

    frames.append(ArrayFrame(
        step=step, array=list(range(n)),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"Find longest palindromic substring in \"{s}\".",
        code_line=1, string_array=chars[:],
        extra={"best": s[0]},
    ))

    for i in range(n):
        # Odd-length expansion
        l, r = i, i
        while l >= 0 and r < n and chars[l] == chars[r]:
            length = r - l + 1
            if length > best_len:
                best_start, best_len = l, length
            step += 1
            frames.append(ArrayFrame(
                step=step, array=list(range(n)),
                pointers={"center": i, "left": l, "right": r},
                highlighted=list(range(l, r + 1)),
                swapped=None, window=[l, r],
                explanation=f"Odd expand from {i}: [{l}..{r}] = \"{s[l:r+1]}\" ✓",
                code_line=8, string_array=chars[:],
                extra={"best": s[best_start:best_start+best_len]},
            ))
            l -= 1
            r += 1

        # Even-length expansion
        l, r = i, i + 1
        while l >= 0 and r < n and chars[l] == chars[r]:
            length = r - l + 1
            if length > best_len:
                best_start, best_len = l, length
            step += 1
            frames.append(ArrayFrame(
                step=step, array=list(range(n)),
                pointers={"left": l, "right": r},
                highlighted=list(range(l, r + 1)),
                swapped=None, window=[l, r],
                explanation=f"Even expand from {i},{i+1}: [{l}..{r}] = \"{s[l:r+1]}\" ✓",
                code_line=10, string_array=chars[:],
                extra={"best": s[best_start:best_start+best_len]},
            ))
            l -= 1
            r += 1

    step += 1
    result = s[best_start:best_start + best_len]
    frames.append(ArrayFrame(
        step=step, array=list(range(n)),
        pointers={}, highlighted=list(range(best_start, best_start + best_len)),
        swapped=None, window=[best_start, best_start + best_len - 1],
        explanation=f"✅ Longest palindrome: \"{result}\" (length {best_len}).",
        code_line=12, string_array=chars[:],
        extra={"result": result},
    ))
    return frames
