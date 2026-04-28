"""
Prefix Sum Pattern (Arrays)
  Problem: Product of Array Except Self
"""
from models.schemas import ArrayFrame


PRODUCT_EXCEPT_SELF_PSEUDOCODE = [
    "def productExceptSelf(nums: list[int]) -> list[int]:",
    "    n = len(nums)",
    "    result = [1] * n",
    "    # Left pass: result[i] = product of nums[0..i-1]",
    "    left_product = 1",
    "    for i in range(n):",
    "        result[i] = left_product",
    "        left_product *= nums[i]",
    "    # Right pass: multiply by product of nums[i+1..n-1]",
    "    right_product = 1",
    "    for i in range(n - 1, -1, -1):",
    "        result[i] *= right_product",
    "        right_product *= nums[i]",
    "    return result",
]


def product_except_self_steps(array: list[int]) -> list[ArrayFrame]:
    arr = array[:]
    n = len(arr)
    frames: list[ArrayFrame] = []
    step = 0
    result = [1] * n

    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"Initialize result=[1]*{n}. We'll do two passes: left then right.",
        code_line=2,
        extra={"result": result[:], "phase": "init"},
    ))

    # Left pass
    left_product = 1
    for i in range(n):
        result[i] = left_product
        step += 1
        frames.append(ArrayFrame(
            step=step, array=arr.copy(),
            pointers={"i": i}, highlighted=[i],
            swapped=None, window=None,
            explanation=(
                f"Left pass: result[{i}] = left_product = {left_product}. "
                f"Then left_product *= nums[{i}]={arr[i]} → {left_product * arr[i]}."
            ),
            code_line=6,
            extra={"result": result[:], "leftProduct": left_product, "phase": "left"},
        ))
        left_product *= arr[i]

    # Right pass
    right_product = 1
    for i in range(n - 1, -1, -1):
        result[i] *= right_product
        step += 1
        frames.append(ArrayFrame(
            step=step, array=arr.copy(),
            pointers={"i": i}, highlighted=[i],
            swapped=None, window=None,
            explanation=(
                f"Right pass: result[{i}] *= right_product={right_product} → {result[i]}. "
                f"Then right_product *= nums[{i}]={arr[i]} → {right_product * arr[i]}."
            ),
            code_line=10,
            extra={"result": result[:], "rightProduct": right_product, "phase": "right"},
        ))
        right_product *= arr[i]

    step += 1
    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"✅ Done! Result = {result}.",
        code_line=12,
        extra={"result": result},
    ))
    return frames
