"""
Sorting Algorithms
  Bubble Sort, Merge Sort, Quick Sort
"""
from models.schemas import ArrayFrame


# ─────────────────────────────────────────────
# Bubble Sort
# ─────────────────────────────────────────────
BUBBLE_SORT_PSEUDOCODE = [
    "def bubbleSort(nums: list[int]) -> list[int]:",
    "    n = len(nums)",
    "    for i in range(n):",
    "        for j in range(n - i - 1):",
    "            if nums[j] > nums[j + 1]:",
    "                nums[j], nums[j + 1] = nums[j + 1], nums[j]",
    "    return nums",
]


def bubble_sort_steps(array: list[int]) -> list[ArrayFrame]:
    arr = array[:]
    n = len(arr)
    frames: list[ArrayFrame] = []
    step = 0
    sorted_boundary = n  # index from which array is sorted

    frames.append(ArrayFrame(
        step=step, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation="Starting Bubble Sort. Largest elements will bubble to the right.",
        code_line=0,
    ))

    for i in range(n):
        sorted_boundary = n - i
        for j in range(sorted_boundary - 1):
            step += 1
            frames.append(ArrayFrame(
                step=step, array=arr.copy(),
                pointers={"j": j, "j+1": j + 1},
                highlighted=[j, j + 1], swapped=None, window=None,
                explanation=f"Compare nums[{j}]={arr[j]} and nums[{j+1}]={arr[j+1]}.",
                code_line=3,
            ))
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                step += 1
                frames.append(ArrayFrame(
                    step=step, array=arr.copy(),
                    pointers={"j": j, "j+1": j + 1},
                    highlighted=[j, j + 1], swapped=[j, j + 1], window=None,
                    explanation=f"Swap! nums[{j}] and nums[{j+1}] → array: {arr}",
                    code_line=4,
                ))

    frames.append(ArrayFrame(
        step=step + 1, array=arr.copy(),
        pointers={}, highlighted=list(range(n)), swapped=None, window=None,
        explanation=f"✅ Array sorted: {arr}",
        code_line=5,
    ))
    return frames


# ─────────────────────────────────────────────
# Merge Sort
# ─────────────────────────────────────────────
MERGE_SORT_PSEUDOCODE = [
    "def mergeSort(nums: list[int], l: int, r: int):",
    "    if l >= r:",
    "        return",
    "    mid = (l + r) // 2",
    "    mergeSort(nums, l, mid)",
    "    mergeSort(nums, mid + 1, r)",
    "    merge(nums, l, mid, r)",
    "",
    "def merge(nums: list[int], l: int, mid: int, r: int):",
    "    left, right = nums[l:mid+1], nums[mid+1:r+1]",
    "    i = j = 0; k = l",
    "    while i < len(left) and j < len(right):",
    "        if left[i] <= right[j]:",
    "            nums[k] = left[i]; i += 1",
    "        else:",
    "            nums[k] = right[j]; j += 1",
    "        k += 1",
]


def merge_sort_steps(array: list[int]) -> list[ArrayFrame]:
    arr = array[:]
    frames: list[ArrayFrame] = []
    step_counter = [0]

    frames.append(ArrayFrame(
        step=0, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation="Starting Merge Sort. We'll recursively split and merge.",
        code_line=0,
    ))

    def merge(a: list[int], l: int, mid: int, r: int):
        left = a[l:mid + 1]
        right = a[mid + 1:r + 1]
        i = j = 0
        k = l

        step_counter[0] += 1
        frames.append(ArrayFrame(
            step=step_counter[0], array=a.copy(),
            pointers={"l": l, "mid": mid, "r": r},
            highlighted=list(range(l, r + 1)), swapped=None, window=[l, r],
            explanation=f"Merging subarrays [{l}..{mid}]={left} and [{mid+1}..{r}]={right}.",
            code_line=7,
        ))

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                a[k] = left[i]
                i += 1
            else:
                a[k] = right[j]
                j += 1
            k += 1
            step_counter[0] += 1
            frames.append(ArrayFrame(
                step=step_counter[0], array=a.copy(),
                pointers={"k": k - 1},
                highlighted=[k - 1], swapped=None, window=[l, r],
                explanation=f"Placed {a[k-1]} at index {k-1}. Array so far: {a[:]}",
                code_line=11,
            ))

        while i < len(left):
            a[k] = left[i]
            i += 1
            k += 1
        while j < len(right):
            a[k] = right[j]
            j += 1
            k += 1

        step_counter[0] += 1
        frames.append(ArrayFrame(
            step=step_counter[0], array=a.copy(),
            pointers={"l": l, "r": r},
            highlighted=list(range(l, r + 1)), swapped=None, window=[l, r],
            explanation=f"Merge complete for [{l}..{r}]: {a[l:r+1]}",
            code_line=12,
        ))

    def sort(a: list[int], l: int, r: int):
        if l >= r:
            return
        mid = (l + r) // 2
        step_counter[0] += 1
        frames.append(ArrayFrame(
            step=step_counter[0], array=a.copy(),
            pointers={"l": l, "mid": mid, "r": r},
            highlighted=list(range(l, r + 1)), swapped=None, window=[l, r],
            explanation=f"Split [{l}..{r}] → left [{l}..{mid}] and right [{mid+1}..{r}].",
            code_line=2,
        ))
        sort(a, l, mid)
        sort(a, mid + 1, r)
        merge(a, l, mid, r)

    sort(arr, 0, len(arr) - 1)

    frames.append(ArrayFrame(
        step=step_counter[0] + 1, array=arr.copy(),
        pointers={}, highlighted=list(range(len(arr))), swapped=None, window=None,
        explanation=f"✅ Array sorted: {arr}",
        code_line=12,
    ))
    return frames


# ─────────────────────────────────────────────
# Quick Sort
# ─────────────────────────────────────────────
QUICK_SORT_PSEUDOCODE = [
    "def quickSort(nums: list[int], low: int, high: int):",
    "    if low < high:",
    "        pi = partition(nums, low, high)",
    "        quickSort(nums, low, pi - 1)",
    "        quickSort(nums, pi + 1, high)",
    "",
    "def partition(nums: list[int], low: int, high: int) -> int:",
    "    pivot = nums[high]",
    "    i = low - 1",
    "    for j in range(low, high):",
    "        if nums[j] <= pivot:",
    "            i += 1",
    "            nums[i], nums[j] = nums[j], nums[i]",
    "    nums[i + 1], nums[high] = nums[high], nums[i + 1]",
    "    return i + 1",
]


def quick_sort_steps(array: list[int]) -> list[ArrayFrame]:
    arr = array[:]
    frames: list[ArrayFrame] = []
    step_counter = [0]

    frames.append(ArrayFrame(
        step=0, array=arr.copy(),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation="Starting Quick Sort. We pick a pivot and partition around it.",
        code_line=0,
    ))

    def partition(a: list[int], low: int, high: int) -> int:
        pivot = a[high]
        i = low - 1
        step_counter[0] += 1
        frames.append(ArrayFrame(
            step=step_counter[0], array=a.copy(),
            pointers={"pivot": high, "i": i, "low": low, "high": high},
            highlighted=[high], swapped=None, window=[low, high],
            explanation=f"Partition [{low}..{high}]: pivot = nums[{high}] = {pivot}, i = {i}.",
            code_line=7,
        ))

        for j in range(low, high):
            step_counter[0] += 1
            frames.append(ArrayFrame(
                step=step_counter[0], array=a.copy(),
                pointers={"pivot": high, "i": i, "j": j},
                highlighted=[j, high], swapped=None, window=[low, high],
                explanation=f"j={j}: nums[{j}]={a[j]} vs pivot={pivot}.",
                code_line=9,
            ))
            if a[j] <= pivot:
                i += 1
                a[i], a[j] = a[j], a[i]
                step_counter[0] += 1
                frames.append(ArrayFrame(
                    step=step_counter[0], array=a.copy(),
                    pointers={"pivot": high, "i": i, "j": j},
                    highlighted=[i, j], swapped=[i, j], window=[low, high],
                    explanation=f"nums[{j}]={a[i]} ≤ pivot → i={i}, swap nums[{i}] and nums[{j}].",
                    code_line=11,
                ))

        a[i + 1], a[high] = a[high], a[i + 1]
        step_counter[0] += 1
        frames.append(ArrayFrame(
            step=step_counter[0], array=a.copy(),
            pointers={"pivot": i + 1},
            highlighted=[i + 1], swapped=[i + 1, high], window=[low, high],
            explanation=f"Place pivot {pivot} at index {i+1}. Left ≤ pivot, Right ≥ pivot.",
            code_line=12,
        ))
        return i + 1

    def sort(a: list[int], low: int, high: int):
        if low < high:
            pi = partition(a, low, high)
            sort(a, low, pi - 1)
            sort(a, pi + 1, high)

    sort(arr, 0, len(arr) - 1)

    frames.append(ArrayFrame(
        step=step_counter[0] + 1, array=arr.copy(),
        pointers={}, highlighted=list(range(len(arr))), swapped=None, window=None,
        explanation=f"✅ Array sorted: {arr}",
        code_line=13,
    ))
    return frames
