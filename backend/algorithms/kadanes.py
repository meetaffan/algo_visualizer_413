"""
Kadane's Algorithm Pattern
  Problem 1: Maximum Subarray  (LeetCode #53)
  Problem 2: Maximum Product Subarray  (LeetCode #152)
"""
from models.schemas import ArrayFrame


# ─────────────────────────────────────────────
# Problem 1 – Maximum Subarray (#53)
# ─────────────────────────────────────────────
MAX_SUBARRAY_PSEUDOCODE = [
    "def maxSubarray(nums: list[int]) -> int:",
    "    curr_sum = max_sum = nums[0]",
    "    start = end = temp_start = 0",
    "    for i in range(1, len(nums)):",
    "        if nums[i] > curr_sum + nums[i]:",
    "            curr_sum = nums[i]",
    "            temp_start = i",
    "        else:",
    "            curr_sum += nums[i]",
    "        if curr_sum > max_sum:",
    "            max_sum = curr_sum",
    "            start, end = temp_start, i",
    "    return max_sum",
]


def max_subarray_steps(array: list[int]) -> list[ArrayFrame]:
    arr = array[:]
    frames: list[ArrayFrame] = []
    curr_sum = arr[0]
    max_sum = arr[0]
    start = end = temp_start = 0
    step = 0

    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={"i": 0},
        highlighted=[0], swapped=None, window=[0, 0],
        explanation=f"Initialise: currSum={curr_sum}, maxSum={max_sum}, start=end=0.",
        code_line=1,
        extra={"currSum": curr_sum, "maxSum": max_sum, "start": start, "end": end},
    ))

    for i in range(1, len(arr)):
        step += 1
        if arr[i] > curr_sum + arr[i]:
            curr_sum = arr[i]
            temp_start = i
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"i": i},
                highlighted=[i], swapped=None, window=[temp_start, i],
                explanation=(
                    f"nums[{i}]={arr[i]} alone is better than extending "
                    f"(currSum={curr_sum}). Start fresh subarray at {i}."
                ),
                code_line=5,
                extra={"currSum": curr_sum, "maxSum": max_sum, "start": start, "end": end},
            ))
        else:
            curr_sum += arr[i]
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"i": i},
                highlighted=list(range(temp_start, i + 1)), swapped=None,
                window=[temp_start, i],
                explanation=f"Extend subarray: currSum += nums[{i}]={arr[i]} → currSum={curr_sum}.",
                code_line=7,
                extra={"currSum": curr_sum, "maxSum": max_sum, "start": start, "end": end},
            ))

        if curr_sum > max_sum:
            max_sum = curr_sum
            start = temp_start
            end = i
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"i": i},
                highlighted=list(range(start, end + 1)), swapped=None,
                window=[start, end],
                explanation=f"New maxSum={max_sum} from subarray [{start}..{end}]!",
                code_line=9,
                extra={"currSum": curr_sum, "maxSum": max_sum, "start": start, "end": end},
            ))

    step += 1
    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={"start": start, "end": end},
        highlighted=list(range(start, end + 1)), swapped=None,
        window=[start, end],
        explanation=f"✅ Maximum subarray sum = {max_sum}, subarray indices [{start}..{end}].",
        code_line=10,
        extra={"maxSum": max_sum, "start": start, "end": end},
    ))
    return frames


# ─────────────────────────────────────────────
# Problem 2 – Maximum Product Subarray (#152)
# ─────────────────────────────────────────────
MAX_PRODUCT_PSEUDOCODE = [
    "def maxProduct(nums: list[int]) -> int:",
    "    max_prod = min_prod = result = nums[0]",
    "    for i in range(1, len(nums)):",
    "        if nums[i] < 0:",
    "            max_prod, min_prod = min_prod, max_prod",
    "        max_prod = max(nums[i], max_prod * nums[i])",
    "        min_prod = min(nums[i], min_prod * nums[i])",
    "        result = max(result, max_prod)",
    "    return result",
]


def max_product_steps(array: list[int]) -> list[ArrayFrame]:
    arr = array[:]
    frames: list[ArrayFrame] = []
    max_prod = min_prod = result = arr[0]
    step = 0

    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={"i": 0},
        highlighted=[0], swapped=None, window=None,
        explanation=f"Initialise: maxProd=minProd=result={arr[0]}.",
        code_line=1,
        extra={"maxProd": max_prod, "minProd": min_prod, "result": result},
    ))

    for i in range(1, len(arr)):
        step += 1
        num = arr[i]
        swapped_note = ""
        if num < 0:
            max_prod, min_prod = min_prod, max_prod
            swapped_note = f"nums[{i}]={num} is negative → swap maxProd & minProd. "

        max_prod = max(num, max_prod * num)
        min_prod = min(num, min_prod * num)
        result = max(result, max_prod)

        frames.append(ArrayFrame(
            step=step, array=arr.copy(),
            pointers={"i": i},
            highlighted=[i], swapped=None, window=None,
            explanation=(
                f"{swapped_note}"
                f"maxProd=max({num}, ...)={max_prod}, "
                f"minProd=min({num}, ...)={min_prod}. "
                f"result={result}."
            ),
            code_line=4,
            extra={"maxProd": max_prod, "minProd": min_prod, "result": result},
        ))

    step += 1
    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"✅ Maximum product subarray = {result}.",
        code_line=7,
        extra={"result": result},
    ))
    return frames
