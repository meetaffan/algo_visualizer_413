"""
Sliding Window Pattern (Arrays)
  Problem: Longest Subarray with Sum K
"""
from models.schemas import ArrayFrame


LONGEST_SUBARRAY_SUM_K_PSEUDOCODE = [
    "def longestSubarrayWithSumK(nums: list[int], k: int) -> int:",
    "    prefix_sum = 0",
    "    max_len = 0",
    "    seen = {0: -1}  # prefix_sum -> earliest index",
    "    for i in range(len(nums)):",
    "        prefix_sum += nums[i]",
    "        if prefix_sum - k in seen:",
    "            max_len = max(max_len, i - seen[prefix_sum - k])",
    "        if prefix_sum not in seen:",
    "            seen[prefix_sum] = i",
    "    return max_len",
]


def longest_subarray_sum_k_steps(array: list[int], k: int) -> list[ArrayFrame]:
    arr = array[:]
    n = len(arr)
    frames: list[ArrayFrame] = []
    step = 0
    prefix_sum = 0
    max_len = 0
    seen: dict[int, int] = {0: -1}

    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"Initialize: prefix_sum=0, max_len=0, seen={{0: -1}}. Target sum k={k}.",
        code_line=1,
        extra={"prefixSum": 0, "maxLen": 0, "seen": {0: -1}},
    ))

    for i in range(n):
        prefix_sum += arr[i]
        step += 1

        complement = prefix_sum - k
        if complement in seen:
            length = i - seen[complement]
            if length > max_len:
                max_len = length
                start = seen[complement] + 1
                frames.append(ArrayFrame(
                    step=step, array=arr.copy(),
                    pointers={"i": i},
                    highlighted=list(range(start, i + 1)),
                    swapped=None, window=[start, i],
                    explanation=(
                        f"prefix_sum={prefix_sum}. prefix_sum-k={complement} found at index {seen[complement]}. "
                        f"Subarray [{start}..{i}] has length {length}. New maxLen={max_len}."
                    ),
                    code_line=7,
                    extra={"prefixSum": prefix_sum, "maxLen": max_len},
                ))
            else:
                frames.append(ArrayFrame(
                    step=step, array=arr.copy(),
                    pointers={"i": i}, highlighted=[i],
                    swapped=None, window=None,
                    explanation=(
                        f"prefix_sum={prefix_sum}. prefix_sum-k={complement} found at index {seen[complement]}. "
                        f"Length {length} ≤ current maxLen={max_len}."
                    ),
                    code_line=7,
                    extra={"prefixSum": prefix_sum, "maxLen": max_len},
                ))
        else:
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"i": i}, highlighted=[i],
                swapped=None, window=None,
                explanation=f"prefix_sum={prefix_sum}. prefix_sum-k={complement} not in seen.",
                code_line=6,
                extra={"prefixSum": prefix_sum, "maxLen": max_len},
            ))

        if prefix_sum not in seen:
            seen[prefix_sum] = i

    step += 1
    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"✅ Longest subarray with sum {k} has length {max_len}.",
        code_line=10,
        extra={"maxLen": max_len},
    ))
    return frames
