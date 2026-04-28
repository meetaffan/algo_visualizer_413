"""
Backtracking Pattern (Strings)
  Problem 1: Permutations (LeetCode #46)
  Problem 2: Letter Combinations of a Phone Number (LeetCode #17)
"""
from models.schemas import ArrayFrame

PERMUTATIONS_PSEUDOCODE = [
    "def permute(nums: list[int]) -> list[list[int]]:",
    "    result = []",
    "    def backtrack(path, remaining):",
    "        if not remaining:",
    "            result.append(path[:])",
    "            return",
    "        for i in range(len(remaining)):",
    "            path.append(remaining[i])",
    "            backtrack(path, remaining[:i] + remaining[i+1:])",
    "            path.pop()",
    "    backtrack([], nums)",
    "    return result",
]

def permutations_steps(array: list[int]) -> list[ArrayFrame]:
    frames: list[ArrayFrame] = []
    step = 0
    result: list[list[int]] = []

    frames.append(ArrayFrame(
        step=step, array=array[:],
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"Generate all permutations of {array}.",
        code_line=1,
        extra={"result": [], "path": []},
    ))

    def backtrack(path: list[int], remaining: list[int]):
        nonlocal step
        if not remaining:
            result.append(path[:])
            step += 1
            frames.append(ArrayFrame(
                step=step, array=array[:],
                pointers={}, highlighted=[], swapped=None, window=None,
                explanation=f"✅ Complete permutation: {path}. Total: {len(result)}.",
                code_line=4,
                extra={"result": [r[:] for r in result], "path": path[:]},
            ))
            return
        for i in range(len(remaining)):
            path.append(remaining[i])
            step += 1
            frames.append(ArrayFrame(
                step=step, array=array[:],
                pointers={}, highlighted=[], swapped=None, window=None,
                explanation=f"Choose {remaining[i]}. Path: {path}. Remaining: {remaining[:i]+remaining[i+1:]}.",
                code_line=7,
                extra={"path": path[:], "remaining": remaining[:i]+remaining[i+1:]},
            ))
            backtrack(path, remaining[:i] + remaining[i + 1:])
            path.pop()

    backtrack([], array[:])

    step += 1
    frames.append(ArrayFrame(
        step=step, array=array[:],
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"✅ All {len(result)} permutations found: {result}.",
        code_line=10,
        extra={"result": result},
    ))
    return frames

LETTER_COMBINATIONS_PSEUDOCODE = [
    "def letterCombinations(digits: str) -> list[str]:",
    "    if not digits: return []",
    "    phone = {'2':'abc','3':'def','4':'ghi','5':'jkl',",
    "             '6':'mno','7':'pqrs','8':'tuv','9':'wxyz'}",
    "    result = []",
    "    def backtrack(i, path):",
    "        if i == len(digits):",
    "            result.append(''.join(path))",
    "            return",
    "        for c in phone[digits[i]]:",
    "            path.append(c)",
    "            backtrack(i + 1, path)",
    "            path.pop()",
    "    backtrack(0, [])",
    "    return result",
]

PHONE = {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
         '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'}

def letter_combinations_steps(digits: str) -> list[ArrayFrame]:
    chars = list(digits)
    frames: list[ArrayFrame] = []
    step = 0
    result: list[str] = []

    frames.append(ArrayFrame(
        step=step, array=list(range(len(chars))),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"Letter combos for \"{digits}\".",
        code_line=1, string_array=chars[:],
        extra={"result": []},
    ))

    if not digits:
        return frames

    def backtrack(i: int, path: list[str]):
        nonlocal step
        if i == len(digits):
            combo = ''.join(path)
            result.append(combo)
            step += 1
            frames.append(ArrayFrame(
                step=step, array=list(range(len(chars))),
                pointers={}, highlighted=[], swapped=None, window=None,
                explanation=f"✅ Combination: \"{combo}\". Total: {len(result)}.",
                code_line=7, string_array=chars[:],
                extra={"result": result[:], "path": path[:]},
            ))
            return
        for c in PHONE.get(digits[i], ''):
            path.append(c)
            step += 1
            frames.append(ArrayFrame(
                step=step, array=list(range(len(chars))),
                pointers={"digit": i}, highlighted=[i],
                swapped=None, window=None,
                explanation=f"Digit '{digits[i]}' -> '{c}'. Path: {''.join(path)}.",
                code_line=10, string_array=chars[:],
                extra={"path": path[:]},
            ))
            backtrack(i + 1, path)
            path.pop()

    backtrack(0, [])

    step += 1
    frames.append(ArrayFrame(
        step=step, array=list(range(len(chars))),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"✅ All {len(result)} combinations: {result}.",
        code_line=14, string_array=chars[:],
        extra={"result": result},
    ))
    return frames
