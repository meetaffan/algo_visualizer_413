"""
Sliding Window Pattern
  Problem 1: Maximum Sum Subarray of Size K  (fixed window)
  Problem 2: Longest Subarray Without Repeating Elements (variable window)
"""
from models.schemas import ArrayFrame


# ─────────────────────────────────────────────
# Problem 1 – Max Sum Subarray of Size K
# ─────────────────────────────────────────────
MAX_SUM_K_PSEUDOCODE = [
    "def maxSumSubarray(nums: list[int], k: int) -> int:",
    "    window_sum = sum(nums[0:k])",
    "    max_sum = window_sum",
    "    for i in range(k, len(nums)):",
    "        window_sum += nums[i] - nums[i - k]",
    "        max_sum = max(max_sum, window_sum)",
    "    return max_sum",
]


def max_sum_k_steps(array: list[int], k: int) -> list[ArrayFrame]:
    arr = array[:]
    n = len(arr)
    frames: list[ArrayFrame] = []
    step = 0

    window_sum = sum(arr[:k])
    max_sum = window_sum

    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={"start": 0, "end": k - 1},
        highlighted=list(range(k)), swapped=None,
        window=[0, k - 1],
        explanation=f"Initial window [0..{k-1}]: sum = {window_sum}. maxSum = {max_sum}.",
        code_line=1,
        extra={"windowSum": window_sum, "maxSum": max_sum},
    ))

    for i in range(k, n):
        step += 1
        outgoing = arr[i - k]
        incoming = arr[i]
        window_sum += incoming - outgoing
        max_sum = max(max_sum, window_sum)
        start = i - k + 1
        end = i

        frames.append(ArrayFrame(
            step=step, array=arr.copy(),
            pointers={"start": start, "end": end},
            highlighted=list(range(start, end + 1)), swapped=None,
            window=[start, end],
            explanation=(
                f"Slide window → remove nums[{i-k}]={outgoing}, add nums[{i}]={incoming}. "
                f"New window [{start}..{end}], sum={window_sum}. maxSum={max_sum}."
            ),
            code_line=4,
            extra={"windowSum": window_sum, "maxSum": max_sum},
        ))

    step += 1
    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"✅ Maximum subarray sum of size {k} is {max_sum}.",
        code_line=6,
        extra={"maxSum": max_sum},
    ))
    return frames


# ─────────────────────────────────────────────
# Problem 2 – Longest Subarray Without Repeating Elements
# (integer array version of LeetCode #3)
# ─────────────────────────────────────────────
LONGEST_UNIQUE_PSEUDOCODE = [
    "def longestUniqueSubarray(nums: list[int]) -> int:",
    "    left, max_len = 0, 0",
    "    seen: set[int] = set()",
    "    for right in range(len(nums)):",
    "        while nums[right] in seen:",
    "            seen.remove(nums[left])",
    "            left += 1",
    "        seen.add(nums[right])",
    "        max_len = max(max_len, right - left + 1)",
    "    return max_len",
]


def longest_unique_steps(array: list[int]) -> list[ArrayFrame]:
    arr = array[:]
    frames: list[ArrayFrame] = []
    left = 0
    max_len = 0
    seen: set[int] = set()
    step = 0

    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={"left": 0, "right": 0},
        highlighted=[], swapped=None, window=[0, 0],
        explanation="Initialise: left=0, right=0, seen={}, maxLen=0.",
        code_line=1,
        extra={"maxLen": max_len, "seen": []},
    ))

    for right in range(len(arr)):
        while arr[right] in seen:
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"left": left, "right": right},
                highlighted=[left, right], swapped=None, window=[left, right],
                explanation=(
                    f"nums[{right}]={arr[right]} already in window → "
                    f"shrink: remove nums[{left}]={arr[left]}, left → {left+1}."
                ),
                code_line=4,
                extra={"maxLen": max_len, "seen": sorted(seen)},
            ))
            seen.remove(arr[left])
            left += 1

        seen.add(arr[right])
        max_len = max(max_len, right - left + 1)
        step += 1
        frames.append(ArrayFrame(
            step=step, array=arr.copy(),
            pointers={"left": left, "right": right},
            highlighted=list(range(left, right + 1)), swapped=None,
            window=[left, right],
            explanation=(
                f"Add nums[{right}]={arr[right]} to window. "
                f"Window [{left}..{right}], length={right-left+1}. maxLen={max_len}."
            ),
            code_line=6,
            extra={"maxLen": max_len, "seen": sorted(seen)},
        ))

    step += 1
    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"✅ Longest subarray without repeating elements has length {max_len}.",
        code_line=8,
        extra={"maxLen": max_len},
    ))
    return frames
