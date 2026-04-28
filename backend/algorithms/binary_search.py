"""
Binary Search Pattern
  Problem 1: Binary Search  (LeetCode #704)
  Problem 2: Find Minimum in Rotated Sorted Array  (LeetCode #153)
"""
from models.schemas import ArrayFrame


# ─────────────────────────────────────────────
# Problem 1 – Classic Binary Search (#704)
# ─────────────────────────────────────────────
BINARY_SEARCH_PSEUDOCODE = [
    "def binarySearch(nums: list[int], target: int) -> int:",
    "    left, right = 0, len(nums) - 1",
    "    while left <= right:",
    "        mid = (left + right) // 2",
    "        if nums[mid] == target:",
    "            return mid",
    "        elif nums[mid] < target:",
    "            left = mid + 1",
    "        else:",
    "            right = mid - 1",
    "    return -1",
]


def binary_search_steps(array: list[int], target: int) -> list[ArrayFrame]:
    arr = sorted(array)
    frames: list[ArrayFrame] = []
    left, right = 0, len(arr) - 1
    step = 0

    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={"left": left, "right": right},
        highlighted=[], swapped=None, window=None,
        explanation=f"Array sorted. left=0, right={right}. Searching for target={target}.",
        code_line=1,
    ))

    while left <= right:
        mid = (left + right) // 2
        step += 1
        frames.append(ArrayFrame(
            step=step, array=arr.copy(),
            pointers={"left": left, "right": right, "mid": mid},
            highlighted=[mid], swapped=None, window=None,
            explanation=f"mid = ({left}+{right})//2 = {mid}. nums[{mid}]={arr[mid]} vs target={target}.",
            code_line=3,
        ))
        if arr[mid] == target:
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"left": left, "right": right, "mid": mid},
                highlighted=[mid], swapped=None, window=None,
                explanation=f"✅ nums[{mid}] == {target}. Target found at index {mid}!",
                code_line=4,
            ))
            return frames
        elif arr[mid] < target:
            left = mid + 1
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"left": left, "right": right},
                highlighted=[left], swapped=None, window=None,
                explanation=f"nums[{mid}]={arr[mid]} < {target} → target is in right half. left → {left}.",
                code_line=5,
            ))
        else:
            right = mid - 1
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"left": left, "right": right},
                highlighted=[right], swapped=None, window=None,
                explanation=f"nums[{mid}]={arr[mid]} > {target} → target is in left half. right → {right}.",
                code_line=6,
            ))

    step += 1
    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"❌ left({left}) > right({right}). Target {target} not in array.",
        code_line=7,
    ))
    return frames


# ─────────────────────────────────────────────
# Problem 2 – Find Minimum in Rotated Sorted Array (#153)
# ─────────────────────────────────────────────
FIND_MIN_ROTATED_PSEUDOCODE = [
    "def findMin(nums: list[int]) -> int:",
    "    left, right = 0, len(nums) - 1",
    "    while left < right:",
    "        mid = (left + right) // 2",
    "        if nums[mid] > nums[right]:",
    "            left = mid + 1  # min is in right half",
    "        else:",
    "            right = mid  # min is in left half",
    "    return nums[left]",
]


def find_min_rotated_steps(array: list[int]) -> list[ArrayFrame]:
    arr = array[:]
    frames: list[ArrayFrame] = []
    left, right = 0, len(arr) - 1
    step = 0

    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={"left": left, "right": right},
        highlighted=[], swapped=None, window=None,
        explanation=f"Rotated sorted array. left=0, right={right}. Find the minimum element.",
        code_line=1,
    ))

    while left < right:
        mid = (left + right) // 2
        step += 1
        frames.append(ArrayFrame(
            step=step, array=arr.copy(),
            pointers={"left": left, "right": right, "mid": mid},
            highlighted=[mid, right], swapped=None, window=None,
            explanation=(
                f"mid={mid} (val={arr[mid]}), right={right} (val={arr[right]}). "
                f"Compare nums[mid] vs nums[right]."
            ),
            code_line=3,
        ))
        if arr[mid] > arr[right]:
            left = mid + 1
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"left": left, "right": right},
                highlighted=[left], swapped=None, window=None,
                explanation=f"nums[mid]={arr[mid]} > nums[right]={arr[right]} → rotation pivot is in right half. left → {left}.",
                code_line=4,
            ))
        else:
            right = mid
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"left": left, "right": right},
                highlighted=[right], swapped=None, window=None,
                explanation=f"nums[mid]={arr[mid]} ≤ nums[right]={arr[right]} → minimum is in left half (including mid). right → {right}.",
                code_line=5,
            ))

    step += 1
    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={"left": left, "right": right},
        highlighted=[left], swapped=None, window=None,
        explanation=f"✅ left == right == {left}. Minimum element is {arr[left]}.",
        code_line=6,
    ))
    return frames
