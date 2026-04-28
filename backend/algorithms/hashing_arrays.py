"""
Hashing Pattern (Arrays)
  Problem 1: Two Sum (unsorted — LeetCode #1)
  Problem 2: Contains Duplicate (LeetCode #217)
"""
from models.schemas import ArrayFrame


# ─────────────────────────────────────────────
# Problem 1 – Two Sum (LeetCode #1)
# ─────────────────────────────────────────────
TWO_SUM_HASH_PSEUDOCODE = [
    "def twoSum(nums: list[int], target: int) -> list[int]:",
    "    seen = {}  # value -> index",
    "    for i in range(len(nums)):",
    "        complement = target - nums[i]",
    "        if complement in seen:",
    "            return [seen[complement], i]",
    "        seen[nums[i]] = i",
    "    return []",
]


def two_sum_hash_steps(array: list[int], target: int) -> list[ArrayFrame]:
    arr = array[:]
    frames: list[ArrayFrame] = []
    step = 0
    seen: dict[int, int] = {}

    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"Find two numbers that sum to {target}. Use a hashmap to store seen values.",
        code_line=1,
        extra={"seen": {}, "target": target},
    ))

    for i in range(len(arr)):
        complement = target - arr[i]
        step += 1

        if complement in seen:
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"i": i}, highlighted=[seen[complement], i],
                swapped=None, window=None,
                explanation=(
                    f"✅ nums[{i}]={arr[i]}, complement={complement} found at index {seen[complement]}! "
                    f"Return [{seen[complement]}, {i}]."
                ),
                code_line=5,
                extra={"seen": dict(seen), "complement": complement},
            ))
            return frames
        else:
            seen[arr[i]] = i
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"i": i}, highlighted=[i],
                swapped=None, window=None,
                explanation=(
                    f"nums[{i}]={arr[i]}, complement={complement} not in seen. "
                    f"Add {arr[i]}→{i} to hashmap."
                ),
                code_line=6,
                extra={"seen": dict(seen), "complement": complement},
            ))

    step += 1
    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation="❌ No two numbers sum to the target.",
        code_line=7,
        extra={"seen": dict(seen)},
    ))
    return frames


# ─────────────────────────────────────────────
# Problem 2 – Contains Duplicate (LeetCode #217)
# ─────────────────────────────────────────────
CONTAINS_DUPLICATE_PSEUDOCODE = [
    "def containsDuplicate(nums: list[int]) -> bool:",
    "    seen = set()",
    "    for i in range(len(nums)):",
    "        if nums[i] in seen:",
    "            return True",
    "        seen.add(nums[i])",
    "    return False",
]


def contains_duplicate_steps(array: list[int]) -> list[ArrayFrame]:
    arr = array[:]
    frames: list[ArrayFrame] = []
    step = 0
    seen: set[int] = set()

    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation="Check if array contains any duplicate. Use a set to track seen values.",
        code_line=1,
        extra={"seen": []},
    ))

    for i in range(len(arr)):
        step += 1
        if arr[i] in seen:
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"i": i}, highlighted=[i],
                swapped=None, window=None,
                explanation=f"✅ Duplicate found! nums[{i}]={arr[i]} already in set.",
                code_line=4,
                extra={"seen": sorted(seen), "duplicate": arr[i]},
            ))
            return frames
        else:
            seen.add(arr[i])
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"i": i}, highlighted=[i],
                swapped=None, window=None,
                explanation=f"nums[{i}]={arr[i]} not in set. Add it. Set = {sorted(seen)}.",
                code_line=5,
                extra={"seen": sorted(seen)},
            ))

    step += 1
    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation="✅ No duplicates found. All elements are unique.",
        code_line=6,
        extra={"seen": sorted(seen)},
    ))
    return frames
