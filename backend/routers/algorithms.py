from fastapi import APIRouter, HTTPException
from models.schemas import AlgorithmRequest, AlgorithmResponse

from algorithms.two_pointers import (
    two_sum_steps, container_water_steps,
    TWO_SUM_PSEUDOCODE, CONTAINER_PSEUDOCODE,
)
from algorithms.sliding_window import (
    max_sum_k_steps, longest_unique_steps,
    MAX_SUM_K_PSEUDOCODE, LONGEST_UNIQUE_PSEUDOCODE,
)
from algorithms.binary_search import (
    binary_search_steps, find_min_rotated_steps,
    BINARY_SEARCH_PSEUDOCODE, FIND_MIN_ROTATED_PSEUDOCODE,
)
from algorithms.prefix_sum import (
    range_sum_steps, subarray_sum_k_steps,
    RANGE_SUM_PSEUDOCODE, SUBARRAY_SUM_K_PSEUDOCODE,
)
from algorithms.kadanes import (
    max_subarray_steps, max_product_steps,
    MAX_SUBARRAY_PSEUDOCODE, MAX_PRODUCT_PSEUDOCODE,
)
from algorithms.sorting import (
    bubble_sort_steps, merge_sort_steps, quick_sort_steps,
    BUBBLE_SORT_PSEUDOCODE, MERGE_SORT_PSEUDOCODE, QUICK_SORT_PSEUDOCODE,
)
from algorithms.dutch_flag import (
    sort_colors_steps, move_zeroes_steps,
    SORT_COLORS_PSEUDOCODE, MOVE_ZEROES_PSEUDOCODE,
)

router = APIRouter(prefix="/api", tags=["algorithms"])


# ── Two Pointers ──────────────────────────────────────────────────────────────

@router.post("/two-pointers/two-sum", response_model=AlgorithmResponse)
def two_sum(req: AlgorithmRequest):
    if req.target is None:
        raise HTTPException(400, "target is required for Two Sum II")
    frames = two_sum_steps(req.array, req.target)
    return AlgorithmResponse(
        algorithm="Two Pointers",
        problem="Two Sum II",
        description="Given a sorted array, find two numbers that add up to a target. Use left and right pointers moving inward.",
        pseudocode=TWO_SUM_PSEUDOCODE,
        total_steps=len(frames),
        frames=frames,
    )


@router.post("/two-pointers/container-water", response_model=AlgorithmResponse)
def container_water(req: AlgorithmRequest):
    frames = container_water_steps(req.array)
    return AlgorithmResponse(
        algorithm="Two Pointers",
        problem="Container With Most Water",
        description="Find two lines that together with the x-axis form a container that holds the most water. Move the shorter boundary inward.",
        pseudocode=CONTAINER_PSEUDOCODE,
        total_steps=len(frames),
        frames=frames,
    )


# ── Sliding Window ────────────────────────────────────────────────────────────

@router.post("/sliding-window/max-sum-k", response_model=AlgorithmResponse)
def max_sum_k(req: AlgorithmRequest):
    k = req.k or 3
    if k > len(req.array):
        raise HTTPException(400, "k cannot be larger than array length")
    frames = max_sum_k_steps(req.array, k)
    return AlgorithmResponse(
        algorithm="Sliding Window",
        problem="Maximum Sum Subarray of Size K",
        description=f"Find the maximum sum of any contiguous subarray of size k={k}. Slide a fixed window across the array.",
        pseudocode=MAX_SUM_K_PSEUDOCODE,
        total_steps=len(frames),
        frames=frames,
    )


@router.post("/sliding-window/longest-unique", response_model=AlgorithmResponse)
def longest_unique(req: AlgorithmRequest):
    frames = longest_unique_steps(req.array)
    return AlgorithmResponse(
        algorithm="Sliding Window",
        problem="Longest Subarray Without Repeating Elements",
        description="Find the length of the longest subarray with all unique elements. Expand right, shrink left on duplicate.",
        pseudocode=LONGEST_UNIQUE_PSEUDOCODE,
        total_steps=len(frames),
        frames=frames,
    )


# ── Binary Search ─────────────────────────────────────────────────────────────

@router.post("/binary-search/search", response_model=AlgorithmResponse)
def binary_search(req: AlgorithmRequest):
    if req.target is None:
        raise HTTPException(400, "target is required for Binary Search")
    frames = binary_search_steps(req.array, req.target)
    return AlgorithmResponse(
        algorithm="Binary Search",
        problem="Binary Search",
        description="Search for a target in a sorted array. Halve the search space each iteration by comparing with the middle element.",
        pseudocode=BINARY_SEARCH_PSEUDOCODE,
        total_steps=len(frames),
        frames=frames,
    )


@router.post("/binary-search/find-min-rotated", response_model=AlgorithmResponse)
def find_min_rotated(req: AlgorithmRequest):
    frames = find_min_rotated_steps(req.array)
    return AlgorithmResponse(
        algorithm="Binary Search",
        problem="Find Minimum in Rotated Sorted Array",
        description="Find the minimum element in a rotated sorted array without searching linearly. Compare mid with right to determine which half contains the minimum.",
        pseudocode=FIND_MIN_ROTATED_PSEUDOCODE,
        total_steps=len(frames),
        frames=frames,
    )


# ── Prefix Sum ────────────────────────────────────────────────────────────────

@router.post("/prefix-sum/range-sum", response_model=AlgorithmResponse)
def range_sum(req: AlgorithmRequest):
    frames = range_sum_steps(req.array, left_q=1, right_q=len(req.array) - 2)
    return AlgorithmResponse(
        algorithm="Prefix Sum",
        problem="Range Sum Query",
        description="Precompute a prefix sum array so any range sum query [l..r] is answered in O(1) as prefix[r+1] - prefix[l].",
        pseudocode=RANGE_SUM_PSEUDOCODE,
        total_steps=len(frames),
        frames=frames,
    )


@router.post("/prefix-sum/subarray-sum-k", response_model=AlgorithmResponse)
def subarray_sum_k(req: AlgorithmRequest):
    if req.target is None:
        raise HTTPException(400, "target (k) is required for Subarray Sum Equals K")
    frames = subarray_sum_k_steps(req.array, req.target)
    return AlgorithmResponse(
        algorithm="Prefix Sum",
        problem="Subarray Sum Equals K",
        description="Count subarrays that sum to k. Use a running prefix sum and a hashmap to find complements in O(n).",
        pseudocode=SUBARRAY_SUM_K_PSEUDOCODE,
        total_steps=len(frames),
        frames=frames,
    )


# ── Kadane's ──────────────────────────────────────────────────────────────────

@router.post("/kadanes/max-subarray", response_model=AlgorithmResponse)
def max_subarray(req: AlgorithmRequest):
    frames = max_subarray_steps(req.array)
    return AlgorithmResponse(
        algorithm="Kadane's Algorithm",
        problem="Maximum Subarray",
        description="Find the contiguous subarray with the largest sum. At each element, decide whether to extend the current subarray or start fresh.",
        pseudocode=MAX_SUBARRAY_PSEUDOCODE,
        total_steps=len(frames),
        frames=frames,
    )


@router.post("/kadanes/max-product", response_model=AlgorithmResponse)
def max_product(req: AlgorithmRequest):
    frames = max_product_steps(req.array)
    return AlgorithmResponse(
        algorithm="Kadane's Algorithm",
        problem="Maximum Product Subarray",
        description="Find the contiguous subarray with the largest product. Track both max and min products because a negative × negative = positive.",
        pseudocode=MAX_PRODUCT_PSEUDOCODE,
        total_steps=len(frames),
        frames=frames,
    )


# ── Sorting ───────────────────────────────────────────────────────────────────

@router.post("/sorting/bubble-sort", response_model=AlgorithmResponse)
def bubble_sort(req: AlgorithmRequest):
    frames = bubble_sort_steps(req.array)
    return AlgorithmResponse(
        algorithm="Sorting",
        problem="Bubble Sort",
        description="Repeatedly swap adjacent elements that are out of order. Largest elements bubble to the right each pass. O(n²) time.",
        pseudocode=BUBBLE_SORT_PSEUDOCODE,
        total_steps=len(frames),
        frames=frames,
    )


@router.post("/sorting/merge-sort", response_model=AlgorithmResponse)
def merge_sort(req: AlgorithmRequest):
    frames = merge_sort_steps(req.array)
    return AlgorithmResponse(
        algorithm="Sorting",
        problem="Merge Sort",
        description="Recursively split the array in half, sort each half, then merge the sorted halves. O(n log n) time, stable sort.",
        pseudocode=MERGE_SORT_PSEUDOCODE,
        total_steps=len(frames),
        frames=frames,
    )


@router.post("/sorting/quick-sort", response_model=AlgorithmResponse)
def quick_sort(req: AlgorithmRequest):
    frames = quick_sort_steps(req.array)
    return AlgorithmResponse(
        algorithm="Sorting",
        problem="Quick Sort",
        description="Pick a pivot, partition the array so elements ≤ pivot are left and ≥ pivot are right, then recursively sort each side. O(n log n) average.",
        pseudocode=QUICK_SORT_PSEUDOCODE,
        total_steps=len(frames),
        frames=frames,
    )


# ── Dutch National Flag ───────────────────────────────────────────────────────

@router.post("/dutch-flag/sort-colors", response_model=AlgorithmResponse)
def sort_colors(req: AlgorithmRequest):
    frames = sort_colors_steps(req.array)
    return AlgorithmResponse(
        algorithm="Dutch National Flag",
        problem="Sort Colors",
        description="Sort array of 0s, 1s, and 2s in one pass using three pointers: low, mid, high. 0s go left, 2s go right, 1s stay in the middle.",
        pseudocode=SORT_COLORS_PSEUDOCODE,
        total_steps=len(frames),
        frames=frames,
    )


@router.post("/dutch-flag/move-zeroes", response_model=AlgorithmResponse)
def move_zeroes(req: AlgorithmRequest):
    frames = move_zeroes_steps(req.array)
    return AlgorithmResponse(
        algorithm="Dutch National Flag",
        problem="Move Zeroes",
        description="Move all zeros to the end of the array while maintaining the relative order of non-zero elements. Use an insert pointer.",
        pseudocode=MOVE_ZEROES_PSEUDOCODE,
        total_steps=len(frames),
        frames=frames,
    )
