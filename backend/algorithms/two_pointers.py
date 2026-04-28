"""
Two Pointers Pattern
  Problem 1: Two Sum II  (sorted array, find pair summing to target)
  Problem 2: Container With Most Water
"""
from models.schemas import ArrayFrame


# ─────────────────────────────────────────────
# Problem 1 – Two Sum II  (LeetCode #167)
# ─────────────────────────────────────────────
TWO_SUM_PSEUDOCODE = [
    "def twoSum(nums: list[int], target: int) -> list[int]:",
    "    left, right = 0, len(nums) - 1",
    "    while left < right:",
    "        s = nums[left] + nums[right]",
    "        if s == target:",
    "            return [left, right]",
    "        elif s < target:",
    "            left += 1",
    "        else:",
    "            right -= 1",
    "    return []",
]


def two_sum_steps(array: list[int], target: int) -> list[ArrayFrame]:
    arr = sorted(array)
    frames: list[ArrayFrame] = []
    left, right = 0, len(arr) - 1
    step = 0

    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={"left": left, "right": right},
        highlighted=[], swapped=None, window=None,
        explanation=f"Initialise: left=0, right={len(arr)-1}. "
                    f"Array is sorted. We'll move pointers inward.",
        code_line=1,
    ))

    while left < right:
        step += 1
        s = arr[left] + arr[right]
        frames.append(ArrayFrame(
            step=step, array=arr.copy(),
            pointers={"left": left, "right": right},
            highlighted=[left, right], swapped=None, window=None,
            explanation=f"nums[{left}]={arr[left]} + nums[{right}]={arr[right]} = {s}. "
                        f"Target = {target}.",
            code_line=3,
        ))
        if s == target:
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"left": left, "right": right},
                highlighted=[left, right], swapped=None, window=None,
                explanation=f"✅ Found! Indices [{left}, {right}] sum to {target}.",
                code_line=4,
            ))
            return frames
        elif s < target:
            left += 1
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"left": left, "right": right},
                highlighted=[left], swapped=None, window=None,
                explanation=f"Sum {s} < target {target} → move left pointer right to {left}.",
                code_line=5,
            ))
        else:
            right -= 1
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"left": left, "right": right},
                highlighted=[right], swapped=None, window=None,
                explanation=f"Sum {s} > target {target} → move right pointer left to {right}.",
                code_line=6,
            ))

    step += 1
    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={"left": left, "right": right},
        highlighted=[], swapped=None, window=None,
        explanation="❌ No pair found that sums to the target.",
        code_line=7,
    ))
    return frames


# ─────────────────────────────────────────────
# Problem 2 – Container With Most Water (#11)
# ─────────────────────────────────────────────
CONTAINER_PSEUDOCODE = [
    "def maxArea(height: list[int]) -> int:",
    "    left, right = 0, len(height) - 1",
    "    max_water = 0",
    "    while left < right:",
    "        h = min(height[left], height[right])",
    "        water = h * (right - left)",
    "        max_water = max(max_water, water)",
    "        if height[left] <= height[right]:",
    "            left += 1",
    "        else:",
    "            right -= 1",
    "    return max_water",
]


def container_water_steps(array: list[int]) -> list[ArrayFrame]:
    arr = array[:]
    frames: list[ArrayFrame] = []
    left, right = 0, len(arr) - 1
    max_water = 0
    step = 0

    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={"left": left, "right": right},
        highlighted=[], swapped=None, window=None,
        explanation="Initialise: left=0, right=last index, maxWater=0.",
        code_line=1,
        extra={"maxWater": max_water},
    ))

    while left < right:
        step += 1
        h = min(arr[left], arr[right])
        water = h * (right - left)
        max_water = max(max_water, water)
        frames.append(ArrayFrame(
            step=step, array=arr.copy(),
            pointers={"left": left, "right": right},
            highlighted=[left, right], swapped=None, window=None,
            explanation=(
                f"height[{left}]={arr[left]}, height[{right}]={arr[right]}. "
                f"Effective height=min({arr[left]},{arr[right]})={h}, "
                f"width={right-left}, water={water}. "
                f"maxWater={max_water}."
            ),
            code_line=5,
            extra={"currentWater": water, "maxWater": max_water},
        ))
        if arr[left] <= arr[right]:
            left += 1
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"left": left, "right": right},
                highlighted=[left], swapped=None, window=None,
                explanation=f"Left height ≤ right height → move left pointer to {left}.",
                code_line=7,
                extra={"maxWater": max_water},
            ))
        else:
            right -= 1
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"left": left, "right": right},
                highlighted=[right], swapped=None, window=None,
                explanation=f"Right height < left height → move right pointer to {right}.",
                code_line=8,
                extra={"maxWater": max_water},
            ))

    step += 1
    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={"left": left, "right": right},
        highlighted=[], swapped=None, window=None,
        explanation=f"✅ Done! Maximum water container holds {max_water} units.",
        code_line=9,
        extra={"maxWater": max_water},
    ))
    return frames
