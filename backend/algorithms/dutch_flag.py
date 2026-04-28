"""
Dutch National Flag / Partition Pattern
  Problem 1: Sort Colors  (LeetCode #75)
  Problem 2: Move Zeroes  (LeetCode #283)
"""
from models.schemas import ArrayFrame


# ─────────────────────────────────────────────
# Problem 1 – Sort Colors (#75) — 3-way partition
# ─────────────────────────────────────────────
SORT_COLORS_PSEUDOCODE = [
    "def sortColors(nums: list[int]) -> list[int]:",
    "    low, mid, high = 0, 0, len(nums) - 1",
    "    while mid <= high:",
    "        if nums[mid] == 0:",
    "            nums[low], nums[mid] = nums[mid], nums[low]",
    "            low += 1; mid += 1",
    "        elif nums[mid] == 1:",
    "            mid += 1",
    "        else:  # nums[mid] == 2",
    "            nums[mid], nums[high] = nums[high], nums[mid]",
    "            high -= 1",
    "    return nums",
]


def sort_colors_steps(array: list[int]) -> list[ArrayFrame]:
    arr = array[:]
    frames: list[ArrayFrame] = []
    low, mid, high = 0, 0, len(arr) - 1
    step = 0

    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={"low": low, "mid": mid, "high": high},
        highlighted=[], swapped=None, window=None,
        explanation="Dutch National Flag: low=0 (0s go here), mid=0 (cursor), high=last (2s go here).",
        code_line=1,
    ))

    while mid <= high:
        step += 1
        frames.append(ArrayFrame(
            step=step, array=arr.copy(),
            pointers={"low": low, "mid": mid, "high": high},
            highlighted=[mid], swapped=None, window=None,
            explanation=f"Inspect nums[mid={mid}] = {arr[mid]}.",
            code_line=2,
        ))
        if arr[mid] == 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"low": low, "mid": mid, "high": high},
                highlighted=[low, mid], swapped=[low, mid], window=None,
                explanation=f"0 found at mid={mid}: swap with low={low}, then low++, mid++.",
                code_line=4,
            ))
            low += 1
            mid += 1
        elif arr[mid] == 1:
            mid += 1
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"low": low, "mid": mid, "high": high},
                highlighted=[mid - 1], swapped=None, window=None,
                explanation=f"1 found at mid={mid-1}: already in place, mid++.",
                code_line=6,
            ))
        else:
            arr[mid], arr[high] = arr[high], arr[mid]
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"low": low, "mid": mid, "high": high},
                highlighted=[mid, high], swapped=[mid, high], window=None,
                explanation=f"2 found at mid={mid}: swap with high={high}, then high--.",
                code_line=8,
            ))
            high -= 1

    step += 1
    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=list(range(len(arr))), swapped=None, window=None,
        explanation=f"✅ Colors sorted: {arr}  (0s | 1s | 2s)",
        code_line=9,
    ))
    return frames


# ─────────────────────────────────────────────
# Problem 2 – Move Zeroes (#283)
# ─────────────────────────────────────────────
MOVE_ZEROES_PSEUDOCODE = [
    "def moveZeroes(nums: list[int]) -> None:",
    "    insert_pos = 0",
    "    for i in range(len(nums)):",
    "        if nums[i] != 0:",
    "            nums[insert_pos] = nums[i]",
    "            insert_pos += 1",
    "    while insert_pos < len(nums):",
    "        nums[insert_pos] = 0",
    "        insert_pos += 1",
]


def move_zeroes_steps(array: list[int]) -> list[ArrayFrame]:
    arr = array[:]
    frames: list[ArrayFrame] = []
    insert_pos = 0
    step = 0

    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={"insertPos": insert_pos},
        highlighted=[], swapped=None, window=None,
        explanation="Move all non-zero elements forward, then fill end with zeros. insertPos=0.",
        code_line=1,
    ))

    for i in range(len(arr)):
        step += 1
        frames.append(ArrayFrame(
            step=step, array=arr.copy(),
            pointers={"i": i, "insertPos": insert_pos},
            highlighted=[i], swapped=None, window=None,
            explanation=f"Check nums[{i}]={arr[i]}.",
            code_line=2,
        ))
        if arr[i] != 0:
            arr[insert_pos] = arr[i]
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"i": i, "insertPos": insert_pos},
                highlighted=[insert_pos, i], swapped=[insert_pos, i] if insert_pos != i else None,
                window=None,
                explanation=f"Non-zero {arr[insert_pos]}: place at insertPos={insert_pos}, insertPos → {insert_pos+1}.",
                code_line=4,
            ))
            insert_pos += 1

    while insert_pos < len(arr):
        arr[insert_pos] = 0
        step += 1
        frames.append(ArrayFrame(
            step=step, array=arr.copy(),
            pointers={"insertPos": insert_pos},
            highlighted=[insert_pos], swapped=None, window=None,
            explanation=f"Fill index {insert_pos} with 0.",
            code_line=6,
        ))
        insert_pos += 1

    step += 1
    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=list(range(len(arr))), swapped=None, window=None,
        explanation=f"✅ Zeroes moved to end: {arr}",
        code_line=7,
    ))
    return frames
