"""
Prefix Sum Pattern
  Problem 1: Range Sum Query  (LeetCode #303)
  Problem 2: Subarray Sum Equals K  (LeetCode #560)
"""
from models.schemas import ArrayFrame


# ─────────────────────────────────────────────
# Problem 1 – Range Sum Query (#303)
# ─────────────────────────────────────────────
RANGE_SUM_PSEUDOCODE = [
    "def buildPrefix(nums: list[int]) -> list[int]:",
    "    prefix = [0] * (len(nums) + 1)",
    "    for i in range(len(nums)):",
    "        prefix[i + 1] = prefix[i] + nums[i]",
    "    return prefix",
    "",
    "def rangeSum(prefix: list[int], l: int, r: int) -> int:",
    "    return prefix[r + 1] - prefix[l]",
]


def range_sum_steps(array: list[int], left_q: int = 1, right_q: int = -1) -> list[ArrayFrame]:
    arr = array[:]
    n = len(arr)
    if right_q == -1 or right_q >= n:
        right_q = n - 1
    if left_q < 0:
        left_q = 0

    frames: list[ArrayFrame] = []
    prefix = [0] * (n + 1)
    step = 0

    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"Original array. We will build a prefix sum array of size {n+1}.",
        code_line=0,
        extra={"prefix": prefix.copy()},
    ))

    for i in range(n):
        prefix[i + 1] = prefix[i] + arr[i]
        step += 1
        frames.append(ArrayFrame(
            step=step, array=arr.copy(),
            pointers={"i": i},
            highlighted=[i], swapped=None, window=None,
            explanation=f"prefix[{i+1}] = prefix[{i}] + nums[{i}] = {prefix[i]} + {arr[i]} = {prefix[i+1]}.",
            code_line=3,
            extra={"prefix": prefix.copy()},
        ))

    # Answer the sample query
    query_sum = prefix[right_q + 1] - prefix[left_q]
    step += 1
    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={"l": left_q, "r": right_q},
        highlighted=list(range(left_q, right_q + 1)), swapped=None,
        window=[left_q, right_q],
        explanation=(
            f"Query: sum[{left_q}..{right_q}] = prefix[{right_q+1}] - prefix[{left_q}] "
            f"= {prefix[right_q+1]} - {prefix[left_q]} = {query_sum}."
        ),
        code_line=6,
        extra={"prefix": prefix.copy(), "queryResult": query_sum},
    ))
    return frames


# ─────────────────────────────────────────────
# Problem 2 – Subarray Sum Equals K (#560)
# ─────────────────────────────────────────────
SUBARRAY_SUM_K_PSEUDOCODE = [
    "def subarraySum(nums: list[int], k: int) -> int:",
    "    count, curr_sum = 0, 0",
    "    hashmap = {0: 1}",
    "    for num in nums:",
    "        curr_sum += num",
    "        if (curr_sum - k) in hashmap:",
    "            count += hashmap[curr_sum - k]",
    "        hashmap[curr_sum] = hashmap.get(curr_sum, 0) + 1",
    "    return count",
]


def subarray_sum_k_steps(array: list[int], target: int) -> list[ArrayFrame]:
    arr = array[:]
    frames: list[ArrayFrame] = []
    count = 0
    curr_sum = 0
    hashmap: dict[int, int] = {0: 1}
    step = 0

    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"Initialise: count=0, currSum=0, hashmap={{0:1}}. Looking for subarrays summing to k={target}.",
        code_line=1,
        extra={"count": count, "currSum": curr_sum, "hashmap": dict(hashmap)},
    ))

    for i, num in enumerate(arr):
        curr_sum += num
        step += 1
        frames.append(ArrayFrame(
            step=step, array=arr.copy(),
            pointers={"i": i},
            highlighted=[i], swapped=None, window=None,
            explanation=f"i={i}: currSum += nums[{i}]={num} → currSum={curr_sum}.",
            code_line=4,
            extra={"count": count, "currSum": curr_sum, "hashmap": dict(hashmap)},
        ))

        complement = curr_sum - target
        if complement in hashmap:
            count += hashmap[complement]
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"i": i},
                highlighted=[i], swapped=None, window=None,
                explanation=(
                    f"currSum - k = {curr_sum} - {target} = {complement} found in hashmap "
                    f"(value={hashmap[complement]}). count → {count}."
                ),
                code_line=6,
                extra={"count": count, "currSum": curr_sum, "hashmap": dict(hashmap)},
            ))

        hashmap[curr_sum] = hashmap.get(curr_sum, 0) + 1
        step += 1
        frames.append(ArrayFrame(
            step=step, array=arr.copy(),
            pointers={"i": i},
            highlighted=[i], swapped=None, window=None,
            explanation=f"Update hashmap: hashmap[{curr_sum}] = {hashmap[curr_sum]}.",
            code_line=7,
            extra={"count": count, "currSum": curr_sum, "hashmap": dict(hashmap)},
        ))

    step += 1
    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"✅ Total subarrays summing to {target}: {count}.",
        code_line=8,
        extra={"count": count},
    ))
    return frames
