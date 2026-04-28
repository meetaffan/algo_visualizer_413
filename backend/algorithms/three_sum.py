"""
Two Pointers Pattern (Arrays)
  Problem: 3Sum — find all unique triplets that sum to zero
"""
from models.schemas import ArrayFrame


THREE_SUM_PSEUDOCODE = [
    "def threeSum(nums: list[int]) -> list[list[int]]:",
    "    nums.sort()",
    "    result = []",
    "    for i in range(len(nums) - 2):",
    "        if i > 0 and nums[i] == nums[i-1]: continue",
    "        left, right = i + 1, len(nums) - 1",
    "        while left < right:",
    "            s = nums[i] + nums[left] + nums[right]",
    "            if s == 0:",
    "                result.append([nums[i], nums[left], nums[right]])",
    "                left += 1; right -= 1",
    "                while left < right and nums[left] == nums[left-1]: left += 1",
    "            elif s < 0: left += 1",
    "            else: right -= 1",
    "    return result",
]


def three_sum_steps(array: list[int]) -> list[ArrayFrame]:
    arr = sorted(array)
    n = len(arr)
    frames: list[ArrayFrame] = []
    step = 0
    triplets: list[list[int]] = []

    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"Sort the array: {arr}. We'll fix one element and use two pointers for the remaining.",
        code_line=1,
        extra={"triplets": []},
    ))

    for i in range(n - 2):
        if i > 0 and arr[i] == arr[i - 1]:
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"i": i}, highlighted=[i],
                swapped=None, window=None,
                explanation=f"Skip duplicate: nums[{i}]={arr[i]} == nums[{i-1}].",
                code_line=4,
                extra={"triplets": triplets[:]},
            ))
            continue

        left, right = i + 1, n - 1
        step += 1
        frames.append(ArrayFrame(
            step=step, array=arr.copy(),
            pointers={"i": i, "left": left, "right": right},
            highlighted=[i], swapped=None, window=None,
            explanation=f"Fix nums[{i}]={arr[i]}. Set left={left}, right={right}.",
            code_line=5,
            extra={"triplets": triplets[:]},
        ))

        while left < right:
            s = arr[i] + arr[left] + arr[right]
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"i": i, "left": left, "right": right},
                highlighted=[i, left, right], swapped=None, window=None,
                explanation=f"nums[{i}]+nums[{left}]+nums[{right}] = {arr[i]}+{arr[left]}+{arr[right]} = {s}.",
                code_line=7,
                extra={"triplets": triplets[:]},
            ))
            if s == 0:
                triplets.append([arr[i], arr[left], arr[right]])
                step += 1
                frames.append(ArrayFrame(
                    step=step, array=arr.copy(),
                    pointers={"i": i, "left": left, "right": right},
                    highlighted=[i, left, right], swapped=None, window=None,
                    explanation=f"✅ Found triplet [{arr[i]}, {arr[left]}, {arr[right]}]!",
                    code_line=9,
                    extra={"triplets": triplets[:]},
                ))
                left += 1
                right -= 1
                while left < right and arr[left] == arr[left - 1]:
                    left += 1
                while left < right and arr[right] == arr[right + 1]:
                    right -= 1
            elif s < 0:
                left += 1
            else:
                right -= 1

    step += 1
    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"✅ Done! Found {len(triplets)} triplet(s): {triplets}.",
        code_line=13,
        extra={"triplets": triplets},
    ))
    return frames
