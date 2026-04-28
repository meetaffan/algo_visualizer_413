"""
Two Pointers Pattern (Strings)
  Problem 1: Valid Palindrome (LeetCode #125)
  Problem 2: Reverse String (LeetCode #344)
"""
from models.schemas import ArrayFrame

VALID_PALINDROME_PSEUDOCODE = [
    "def isPalindrome(s: str) -> bool:",
    "    s = ''.join(c.lower() for c in s if c.isalnum())",
    "    left, right = 0, len(s) - 1",
    "    while left < right:",
    "        if s[left] != s[right]: return False",
    "        left += 1; right -= 1",
    "    return True",
]

def valid_palindrome_steps(s: str) -> list[ArrayFrame]:
    cleaned = ''.join(c.lower() for c in s if c.isalnum())
    chars = list(cleaned)
    frames: list[ArrayFrame] = []
    step = 0
    left, right = 0, len(chars) - 1

    frames.append(ArrayFrame(
        step=step, array=list(range(len(chars))),
        pointers={"left": left, "right": right},
        highlighted=[], swapped=None, window=None,
        explanation=f"Cleaned: \"{cleaned}\". Compare from both ends.",
        code_line=2, string_array=chars[:],
    ))

    while left < right:
        step += 1
        if chars[left] != chars[right]:
            frames.append(ArrayFrame(
                step=step, array=list(range(len(chars))),
                pointers={"left": left, "right": right},
                highlighted=[left, right], swapped=None, window=None,
                explanation=f"'{chars[left]}' != '{chars[right]}'. Not a palindrome!",
                code_line=4, string_array=chars[:],
            ))
            return frames
        frames.append(ArrayFrame(
            step=step, array=list(range(len(chars))),
            pointers={"left": left, "right": right},
            highlighted=[left, right], swapped=None, window=None,
            explanation=f"'{chars[left]}' == '{chars[right]}' ✓",
            code_line=5, string_array=chars[:],
        ))
        left += 1
        right -= 1

    step += 1
    frames.append(ArrayFrame(
        step=step, array=list(range(len(chars))),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"✅ \"{cleaned}\" is a palindrome!",
        code_line=6, string_array=chars[:],
    ))
    return frames

REVERSE_STRING_PSEUDOCODE = [
    "def reverseString(s: list[str]) -> None:",
    "    left, right = 0, len(s) - 1",
    "    while left < right:",
    "        s[left], s[right] = s[right], s[left]",
    "        left += 1; right -= 1",
]

def reverse_string_steps(s: str) -> list[ArrayFrame]:
    chars = list(s)
    frames: list[ArrayFrame] = []
    step = 0
    left, right = 0, len(chars) - 1

    frames.append(ArrayFrame(
        step=step, array=list(range(len(chars))),
        pointers={"left": left, "right": right},
        highlighted=[], swapped=None, window=None,
        explanation=f"Reverse \"{s}\" in-place.",
        code_line=1, string_array=chars[:],
    ))

    while left < right:
        step += 1
        chars[left], chars[right] = chars[right], chars[left]
        frames.append(ArrayFrame(
            step=step, array=list(range(len(chars))),
            pointers={"left": left, "right": right},
            highlighted=[left, right], swapped=[left, right], window=None,
            explanation=f"Swap '{chars[right]}' <-> '{chars[left]}'. Now: \"{''.join(chars)}\"",
            code_line=3, string_array=chars[:],
        ))
        left += 1
        right -= 1

    step += 1
    frames.append(ArrayFrame(
        step=step, array=list(range(len(chars))),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"✅ Reversed: \"{''.join(chars)}\"",
        code_line=4, string_array=chars[:],
    ))
    return frames
