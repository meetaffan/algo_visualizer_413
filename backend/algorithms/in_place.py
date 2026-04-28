"""
In-place Manipulation Pattern (Arrays)
  Problem: Rotate Array
  (Move Zeroes already exists in dutch_flag.py)
"""
from models.schemas import ArrayFrame


ROTATE_ARRAY_PSEUDOCODE = [
    "def rotate(nums: list[int], k: int) -> None:",
    "    k = k % len(nums)",
    "    def reverse(l, r):",
    "        while l < r:",
    "            nums[l], nums[r] = nums[r], nums[l]",
    "            l += 1; r -= 1",
    "    reverse(0, len(nums) - 1)   # reverse all",
    "    reverse(0, k - 1)           # reverse first k",
    "    reverse(k, len(nums) - 1)   # reverse rest",
]


def rotate_array_steps(array: list[int], k: int) -> list[ArrayFrame]:
    arr = array[:]
    n = len(arr)
    k = k % n
    frames: list[ArrayFrame] = []
    step = 0

    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"Rotate array right by k={k} positions. We'll use the reverse approach.",
        code_line=1,
        extra={"k": k},
    ))

    def reverse_section(arr, l, r, phase_name, code_ln):
        nonlocal step
        step += 1
        frames.append(ArrayFrame(
            step=step, array=arr.copy(),
            pointers={"left": l, "right": r},
            highlighted=list(range(l, r + 1)), swapped=None, window=[l, r],
            explanation=f"{phase_name}: reverse [{l}..{r}].",
            code_line=code_ln,
        ))
        while l < r:
            arr[l], arr[r] = arr[r], arr[l]
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"left": l, "right": r},
                highlighted=[l, r], swapped=[l, r], window=None,
                explanation=f"Swap arr[{l}]={arr[r]} ↔ arr[{r}]={arr[l]}.",
                code_line=4,
            ))
            l += 1
            r -= 1

    # Step 1: Reverse entire array
    reverse_section(arr, 0, n - 1, "Step 1: Reverse all", 6)
    # Step 2: Reverse first k
    reverse_section(arr, 0, k - 1, "Step 2: Reverse first k", 7)
    # Step 3: Reverse rest
    reverse_section(arr, k, n - 1, "Step 3: Reverse rest", 8)

    step += 1
    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"✅ Array rotated right by {k}: {arr}.",
        code_line=8,
    ))
    return frames
