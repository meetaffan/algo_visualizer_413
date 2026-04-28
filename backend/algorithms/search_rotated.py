"""
Binary Search Pattern (Arrays)
  Problem: Search in Rotated Sorted Array
"""
from models.schemas import ArrayFrame


SEARCH_ROTATED_PSEUDOCODE = [
    "def search(nums: list[int], target: int) -> int:",
    "    left, right = 0, len(nums) - 1",
    "    while left <= right:",
    "        mid = (left + right) // 2",
    "        if nums[mid] == target: return mid",
    "        if nums[left] <= nums[mid]:  # left half sorted",
    "            if nums[left] <= target < nums[mid]:",
    "                right = mid - 1",
    "            else: left = mid + 1",
    "        else:  # right half sorted",
    "            if nums[mid] < target <= nums[right]:",
    "                left = mid + 1",
    "            else: right = mid - 1",
    "    return -1",
]


def search_rotated_steps(array: list[int], target: int) -> list[ArrayFrame]:
    arr = array[:]
    frames: list[ArrayFrame] = []
    step = 0
    left, right = 0, len(arr) - 1

    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={"left": left, "right": right},
        highlighted=[], swapped=None, window=None,
        explanation=f"Search for target={target} in rotated sorted array. left=0, right={right}.",
        code_line=1,
    ))

    while left <= right:
        mid = (left + right) // 2
        step += 1
        frames.append(ArrayFrame(
            step=step, array=arr.copy(),
            pointers={"left": left, "right": right, "mid": mid},
            highlighted=[mid], swapped=None, window=None,
            explanation=f"mid={mid}, nums[mid]={arr[mid]}. Target={target}.",
            code_line=3,
        ))

        if arr[mid] == target:
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"left": left, "right": right, "mid": mid},
                highlighted=[mid], swapped=None, window=None,
                explanation=f"✅ Found target {target} at index {mid}!",
                code_line=4,
            ))
            return frames

        if arr[left] <= arr[mid]:
            # Left half is sorted
            if arr[left] <= target < arr[mid]:
                step += 1
                frames.append(ArrayFrame(
                    step=step, array=arr.copy(),
                    pointers={"left": left, "right": right, "mid": mid},
                    highlighted=[left, mid], swapped=None, window=None,
                    explanation=f"Left half sorted. {arr[left]} ≤ {target} < {arr[mid]} → search left: right = {mid-1}.",
                    code_line=6,
                ))
                right = mid - 1
            else:
                step += 1
                frames.append(ArrayFrame(
                    step=step, array=arr.copy(),
                    pointers={"left": left, "right": right, "mid": mid},
                    highlighted=[left, mid], swapped=None, window=None,
                    explanation=f"Left half sorted but target not in [{arr[left]},{arr[mid]}). Search right: left = {mid+1}.",
                    code_line=7,
                ))
                left = mid + 1
        else:
            # Right half is sorted
            if arr[mid] < target <= arr[right]:
                step += 1
                frames.append(ArrayFrame(
                    step=step, array=arr.copy(),
                    pointers={"left": left, "right": right, "mid": mid},
                    highlighted=[mid, right], swapped=None, window=None,
                    explanation=f"Right half sorted. {arr[mid]} < {target} ≤ {arr[right]} → search right: left = {mid+1}.",
                    code_line=10,
                ))
                left = mid + 1
            else:
                step += 1
                frames.append(ArrayFrame(
                    step=step, array=arr.copy(),
                    pointers={"left": left, "right": right, "mid": mid},
                    highlighted=[mid, right], swapped=None, window=None,
                    explanation=f"Right half sorted but target not in ({arr[mid]},{arr[right]}]. Search left: right = {mid-1}.",
                    code_line=11,
                ))
                right = mid - 1

    step += 1
    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"❌ Target {target} not found in the array.",
        code_line=12,
    ))
    return frames
