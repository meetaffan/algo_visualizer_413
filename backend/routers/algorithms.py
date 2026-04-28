from fastapi import APIRouter, HTTPException
from models.schemas import AlgorithmRequest, AlgorithmResponse

# ── Array algorithms ──────────────────────────────────────────────────────────
from algorithms.two_pointers import (
    two_sum_steps, container_water_steps,
    TWO_SUM_PSEUDOCODE, CONTAINER_PSEUDOCODE,
)
from algorithms.three_sum import three_sum_steps, THREE_SUM_PSEUDOCODE
from algorithms.sliding_window import (
    max_sum_k_steps, longest_unique_steps,
    MAX_SUM_K_PSEUDOCODE, LONGEST_UNIQUE_PSEUDOCODE,
)
from algorithms.longest_subarray_sum_k import (
    longest_subarray_sum_k_steps, LONGEST_SUBARRAY_SUM_K_PSEUDOCODE,
)
from algorithms.binary_search import (
    binary_search_steps, find_min_rotated_steps,
    BINARY_SEARCH_PSEUDOCODE, FIND_MIN_ROTATED_PSEUDOCODE,
)
from algorithms.search_rotated import (
    search_rotated_steps, SEARCH_ROTATED_PSEUDOCODE,
)
from algorithms.prefix_sum import (
    range_sum_steps, subarray_sum_k_steps,
    RANGE_SUM_PSEUDOCODE, SUBARRAY_SUM_K_PSEUDOCODE,
)
from algorithms.product_except_self import (
    product_except_self_steps, PRODUCT_EXCEPT_SELF_PSEUDOCODE,
)
from algorithms.kadanes import (
    max_subarray_steps, max_product_steps,
    MAX_SUBARRAY_PSEUDOCODE, MAX_PRODUCT_PSEUDOCODE,
)
from algorithms.sorting import (
    bubble_sort_steps, merge_sort_steps, quick_sort_steps,
    BUBBLE_SORT_PSEUDOCODE, MERGE_SORT_PSEUDOCODE, QUICK_SORT_PSEUDOCODE,
)
from algorithms.sorting_greedy import (
    merge_intervals_steps, meeting_rooms_steps,
    MERGE_INTERVALS_PSEUDOCODE, MEETING_ROOMS_PSEUDOCODE,
)
from algorithms.dutch_flag import (
    sort_colors_steps, move_zeroes_steps,
    SORT_COLORS_PSEUDOCODE, MOVE_ZEROES_PSEUDOCODE,
)
from algorithms.in_place import rotate_array_steps, ROTATE_ARRAY_PSEUDOCODE
from algorithms.hashing_arrays import (
    two_sum_hash_steps, contains_duplicate_steps,
    TWO_SUM_HASH_PSEUDOCODE, CONTAINS_DUPLICATE_PSEUDOCODE,
)
from algorithms.matrix import (
    spiral_matrix_steps, set_matrix_zeroes_steps,
    SPIRAL_MATRIX_PSEUDOCODE, SET_MATRIX_ZEROES_PSEUDOCODE,
)

# ── String algorithms ────────────────────────────────────────────────────────
from algorithms.string_two_pointers import (
    valid_palindrome_steps, reverse_string_steps,
    VALID_PALINDROME_PSEUDOCODE, REVERSE_STRING_PSEUDOCODE,
)
from algorithms.string_sliding_window import (
    longest_substring_steps, min_window_substring_steps,
    LONGEST_SUBSTRING_PSEUDOCODE, MIN_WINDOW_SUBSTRING_PSEUDOCODE,
)
from algorithms.string_hashing import (
    valid_anagram_steps, group_anagrams_steps,
    VALID_ANAGRAM_PSEUDOCODE, GROUP_ANAGRAMS_PSEUDOCODE,
)
from algorithms.string_palindrome import (
    longest_palindromic_steps, LONGEST_PALINDROMIC_PSEUDOCODE,
)
from algorithms.string_stack import (
    valid_parentheses_steps, decode_string_steps,
    VALID_PARENTHESES_PSEUDOCODE, DECODE_STRING_PSEUDOCODE,
)
from algorithms.string_backtracking import (
    permutations_steps, letter_combinations_steps,
    PERMUTATIONS_PSEUDOCODE, LETTER_COMBINATIONS_PSEUDOCODE,
)
from algorithms.string_greedy import (
    partition_labels_steps, PARTITION_LABELS_PSEUDOCODE,
)

router = APIRouter(prefix="/api", tags=["algorithms"])


# ══════════════════════════════════════════════════════════════════════════════
# ARRAY ENDPOINTS
# ══════════════════════════════════════════════════════════════════════════════

# ── Two Pointers ──────────────────────────────────────────────────────────────

@router.post("/two-pointers/two-sum", response_model=AlgorithmResponse)
def two_sum(req: AlgorithmRequest):
    if req.target is None:
        raise HTTPException(400, "target is required for Two Sum II")
    frames = two_sum_steps(req.array, req.target)
    return AlgorithmResponse(
        algorithm="Two Pointers", problem="Two Sum II",
        description="Given a sorted array, find two numbers that add up to a target. Use left and right pointers moving inward.",
        pseudocode=TWO_SUM_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )


@router.post("/two-pointers/container-water", response_model=AlgorithmResponse)
def container_water(req: AlgorithmRequest):
    frames = container_water_steps(req.array)
    return AlgorithmResponse(
        algorithm="Two Pointers", problem="Container With Most Water",
        description="Find two lines that together with the x-axis form a container that holds the most water.",
        pseudocode=CONTAINER_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )


@router.post("/two-pointers/three-sum", response_model=AlgorithmResponse)
def three_sum(req: AlgorithmRequest):
    frames = three_sum_steps(req.array)
    return AlgorithmResponse(
        algorithm="Two Pointers", problem="3Sum",
        description="Find all unique triplets in the array that sum to zero. Sort + fix one element + two pointers.",
        pseudocode=THREE_SUM_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )


# ── Sliding Window ────────────────────────────────────────────────────────────

@router.post("/sliding-window/max-sum-k", response_model=AlgorithmResponse)
def max_sum_k(req: AlgorithmRequest):
    k = req.k or 3
    if k > len(req.array):
        raise HTTPException(400, "k cannot be larger than array length")
    frames = max_sum_k_steps(req.array, k)
    return AlgorithmResponse(
        algorithm="Sliding Window", problem="Maximum Sum Subarray of Size K",
        description=f"Find the maximum sum of any contiguous subarray of size k={k}.",
        pseudocode=MAX_SUM_K_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )


@router.post("/sliding-window/longest-subarray-sum-k", response_model=AlgorithmResponse)
def longest_subarray_sum_k(req: AlgorithmRequest):
    if req.target is None:
        raise HTTPException(400, "target (k) is required")
    frames = longest_subarray_sum_k_steps(req.array, req.target)
    return AlgorithmResponse(
        algorithm="Sliding Window", problem="Longest Subarray with Sum K",
        description="Find the longest subarray whose elements sum to k using prefix sums + hashmap.",
        pseudocode=LONGEST_SUBARRAY_SUM_K_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )


# ── Prefix Sum ────────────────────────────────────────────────────────────────

@router.post("/prefix-sum/subarray-sum-k", response_model=AlgorithmResponse)
def subarray_sum_k(req: AlgorithmRequest):
    if req.target is None:
        raise HTTPException(400, "target (k) is required for Subarray Sum Equals K")
    frames = subarray_sum_k_steps(req.array, req.target)
    return AlgorithmResponse(
        algorithm="Prefix Sum", problem="Subarray Sum Equals K",
        description="Count subarrays that sum to k. Use a running prefix sum and a hashmap.",
        pseudocode=SUBARRAY_SUM_K_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )


@router.post("/prefix-sum/product-except-self", response_model=AlgorithmResponse)
def product_except_self(req: AlgorithmRequest):
    frames = product_except_self_steps(req.array)
    return AlgorithmResponse(
        algorithm="Prefix Sum", problem="Product of Array Except Self",
        description="Return an array where each element is the product of all other elements. Two-pass O(n) approach.",
        pseudocode=PRODUCT_EXCEPT_SELF_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )


# ── Kadane's ──────────────────────────────────────────────────────────────────

@router.post("/kadanes/max-subarray", response_model=AlgorithmResponse)
def max_subarray(req: AlgorithmRequest):
    frames = max_subarray_steps(req.array)
    return AlgorithmResponse(
        algorithm="Kadane's Algorithm", problem="Maximum Subarray",
        description="Find the contiguous subarray with the largest sum.",
        pseudocode=MAX_SUBARRAY_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )


# ── Binary Search ─────────────────────────────────────────────────────────────

@router.post("/binary-search/search", response_model=AlgorithmResponse)
def binary_search(req: AlgorithmRequest):
    if req.target is None:
        raise HTTPException(400, "target is required for Binary Search")
    frames = binary_search_steps(req.array, req.target)
    return AlgorithmResponse(
        algorithm="Binary Search", problem="Binary Search",
        description="Search for a target in a sorted array by halving the search space.",
        pseudocode=BINARY_SEARCH_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )


@router.post("/binary-search/search-rotated", response_model=AlgorithmResponse)
def search_rotated(req: AlgorithmRequest):
    if req.target is None:
        raise HTTPException(400, "target is required")
    frames = search_rotated_steps(req.array, req.target)
    return AlgorithmResponse(
        algorithm="Binary Search", problem="Search in Rotated Sorted Array",
        description="Search for a target in a rotated sorted array using modified binary search.",
        pseudocode=SEARCH_ROTATED_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )


# ── Sorting + Greedy ──────────────────────────────────────────────────────────

@router.post("/sorting-greedy/merge-intervals", response_model=AlgorithmResponse)
def merge_intervals(req: AlgorithmRequest):
    frames = merge_intervals_steps(req.array)
    return AlgorithmResponse(
        algorithm="Sorting + Greedy", problem="Merge Intervals",
        description="Merge overlapping intervals. Input as flat pairs: [1,3,2,6,8,10].",
        pseudocode=MERGE_INTERVALS_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )


@router.post("/sorting-greedy/meeting-rooms", response_model=AlgorithmResponse)
def meeting_rooms(req: AlgorithmRequest):
    frames = meeting_rooms_steps(req.array)
    return AlgorithmResponse(
        algorithm="Sorting + Greedy", problem="Meeting Rooms",
        description="Can a person attend all meetings? Input as flat pairs: [0,30,5,10,15,20].",
        pseudocode=MEETING_ROOMS_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )


# ── In-place Manipulation ────────────────────────────────────────────────────

@router.post("/in-place/move-zeroes", response_model=AlgorithmResponse)
def move_zeroes(req: AlgorithmRequest):
    frames = move_zeroes_steps(req.array)
    return AlgorithmResponse(
        algorithm="In-place Manipulation", problem="Move Zeroes",
        description="Move all zeros to the end while maintaining relative order of non-zero elements.",
        pseudocode=MOVE_ZEROES_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )


@router.post("/in-place/rotate-array", response_model=AlgorithmResponse)
def rotate_array(req: AlgorithmRequest):
    k = req.k or 3
    frames = rotate_array_steps(req.array, k)
    return AlgorithmResponse(
        algorithm="In-place Manipulation", problem="Rotate Array",
        description=f"Rotate array right by k={k} positions using the three-reverse trick.",
        pseudocode=ROTATE_ARRAY_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )


# ── Hashing (Arrays) ─────────────────────────────────────────────────────────

@router.post("/hashing/two-sum", response_model=AlgorithmResponse)
def two_sum_hash(req: AlgorithmRequest):
    if req.target is None:
        raise HTTPException(400, "target is required")
    frames = two_sum_hash_steps(req.array, req.target)
    return AlgorithmResponse(
        algorithm="Hashing", problem="Two Sum",
        description="Find two numbers that sum to target using a hashmap. O(n) time.",
        pseudocode=TWO_SUM_HASH_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )


@router.post("/hashing/contains-duplicate", response_model=AlgorithmResponse)
def contains_duplicate(req: AlgorithmRequest):
    frames = contains_duplicate_steps(req.array)
    return AlgorithmResponse(
        algorithm="Hashing", problem="Contains Duplicate",
        description="Check if any value appears at least twice using a set.",
        pseudocode=CONTAINS_DUPLICATE_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )


# ── Matrix (2D Arrays) ───────────────────────────────────────────────────────

@router.post("/matrix/spiral-matrix", response_model=AlgorithmResponse)
def spiral_matrix(req: AlgorithmRequest):
    cols = req.k or 3
    frames = spiral_matrix_steps(req.array, cols)
    return AlgorithmResponse(
        algorithm="Matrix", problem="Spiral Matrix",
        description=f"Traverse matrix in spiral order. Flat array with {cols} columns.",
        pseudocode=SPIRAL_MATRIX_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )


@router.post("/matrix/set-matrix-zeroes", response_model=AlgorithmResponse)
def set_matrix_zeroes(req: AlgorithmRequest):
    cols = req.k or 3
    frames = set_matrix_zeroes_steps(req.array, cols)
    return AlgorithmResponse(
        algorithm="Matrix", problem="Set Matrix Zeroes",
        description=f"Set entire row/col to zero if any element is zero. Flat array with {cols} columns.",
        pseudocode=SET_MATRIX_ZEROES_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )


# ══════════════════════════════════════════════════════════════════════════════
# STRING ENDPOINTS
# ══════════════════════════════════════════════════════════════════════════════

# ── Two Pointers (Strings) ───────────────────────────────────────────────────

@router.post("/string/two-pointers/valid-palindrome", response_model=AlgorithmResponse)
def valid_palindrome(req: AlgorithmRequest):
    s = req.string_input or "racecar"
    frames = valid_palindrome_steps(s)
    return AlgorithmResponse(
        algorithm="Two Pointers", problem="Valid Palindrome",
        description="Check if a string is a palindrome using two pointers from both ends.",
        pseudocode=VALID_PALINDROME_PSEUDOCODE, total_steps=len(frames), frames=frames, category="string",
    )


@router.post("/string/two-pointers/reverse-string", response_model=AlgorithmResponse)
def reverse_string(req: AlgorithmRequest):
    s = req.string_input or "hello"
    frames = reverse_string_steps(s)
    return AlgorithmResponse(
        algorithm="Two Pointers", problem="Reverse String",
        description="Reverse a string in-place using two pointers.",
        pseudocode=REVERSE_STRING_PSEUDOCODE, total_steps=len(frames), frames=frames, category="string",
    )


# ── Sliding Window (Strings) ─────────────────────────────────────────────────

@router.post("/string/sliding-window/longest-substring", response_model=AlgorithmResponse)
def longest_substring(req: AlgorithmRequest):
    s = req.string_input or "abcabcbb"
    frames = longest_substring_steps(s)
    return AlgorithmResponse(
        algorithm="Sliding Window", problem="Longest Substring Without Repeating Characters",
        description="Find the length of the longest substring without repeating characters.",
        pseudocode=LONGEST_SUBSTRING_PSEUDOCODE, total_steps=len(frames), frames=frames, category="string",
    )


@router.post("/string/sliding-window/min-window-substring", response_model=AlgorithmResponse)
def min_window_substring(req: AlgorithmRequest):
    s = req.string_input or "ADOBECODEBANC"
    t = req.string_input2 or "ABC"
    frames = min_window_substring_steps(s, t)
    return AlgorithmResponse(
        algorithm="Sliding Window", problem="Minimum Window Substring",
        description=f"Find the smallest window in \"{s}\" containing all characters of \"{t}\".",
        pseudocode=MIN_WINDOW_SUBSTRING_PSEUDOCODE, total_steps=len(frames), frames=frames, category="string",
    )


# ── Hashing / Frequency Count (Strings) ──────────────────────────────────────

@router.post("/string/hashing/valid-anagram", response_model=AlgorithmResponse)
def valid_anagram(req: AlgorithmRequest):
    s = req.string_input or "anagram"
    t = req.string_input2 or "nagaram"
    frames = valid_anagram_steps(s, t)
    return AlgorithmResponse(
        algorithm="Hashing", problem="Valid Anagram",
        description=f"Check if \"{t}\" is an anagram of \"{s}\" using frequency counting.",
        pseudocode=VALID_ANAGRAM_PSEUDOCODE, total_steps=len(frames), frames=frames, category="string",
    )


@router.post("/string/hashing/group-anagrams", response_model=AlgorithmResponse)
def group_anagrams(req: AlgorithmRequest):
    s = req.string_input or "eat,tea,tan,ate,nat,bat"
    words = [w.strip() for w in s.split(",")]
    frames = group_anagrams_steps(words)
    return AlgorithmResponse(
        algorithm="Hashing", problem="Group Anagrams",
        description="Group strings that are anagrams of each other using sorted keys.",
        pseudocode=GROUP_ANAGRAMS_PSEUDOCODE, total_steps=len(frames), frames=frames, category="string",
    )


# ── Expand Around Center (Strings) ───────────────────────────────────────────

@router.post("/string/palindrome/longest-palindromic", response_model=AlgorithmResponse)
def longest_palindromic(req: AlgorithmRequest):
    s = req.string_input or "babad"
    frames = longest_palindromic_steps(s)
    return AlgorithmResponse(
        algorithm="Expand Around Center", problem="Longest Palindromic Substring",
        description="Find the longest palindromic substring by expanding around each center.",
        pseudocode=LONGEST_PALINDROMIC_PSEUDOCODE, total_steps=len(frames), frames=frames, category="string",
    )


# ── Stack-Based (Strings) ────────────────────────────────────────────────────

@router.post("/string/stack/valid-parentheses", response_model=AlgorithmResponse)
def valid_parentheses(req: AlgorithmRequest):
    s = req.string_input or "({[]})"
    frames = valid_parentheses_steps(s)
    return AlgorithmResponse(
        algorithm="Stack-Based", problem="Valid Parentheses",
        description="Check if brackets are properly matched using a stack.",
        pseudocode=VALID_PARENTHESES_PSEUDOCODE, total_steps=len(frames), frames=frames, category="string",
    )


@router.post("/string/stack/decode-string", response_model=AlgorithmResponse)
def decode_string(req: AlgorithmRequest):
    s = req.string_input or "3[a2[c]]"
    frames = decode_string_steps(s)
    return AlgorithmResponse(
        algorithm="Stack-Based", problem="Decode String",
        description="Decode an encoded string like '3[a2[c]]' -> 'accaccacc' using a stack.",
        pseudocode=DECODE_STRING_PSEUDOCODE, total_steps=len(frames), frames=frames, category="string",
    )


# ── Backtracking (Strings) ───────────────────────────────────────────────────

@router.post("/string/backtracking/permutations", response_model=AlgorithmResponse)
def permutations(req: AlgorithmRequest):
    arr = req.array if req.array else [1, 2, 3]
    frames = permutations_steps(arr)
    return AlgorithmResponse(
        algorithm="Backtracking", problem="Permutations",
        description="Generate all permutations using backtracking.",
        pseudocode=PERMUTATIONS_PSEUDOCODE, total_steps=len(frames), frames=frames, category="string",
    )


@router.post("/string/backtracking/letter-combinations", response_model=AlgorithmResponse)
def letter_combinations(req: AlgorithmRequest):
    digits = req.string_input or "23"
    frames = letter_combinations_steps(digits)
    return AlgorithmResponse(
        algorithm="Backtracking", problem="Letter Combinations of a Phone Number",
        description=f"Find all letter combinations for digits \"{digits}\".",
        pseudocode=LETTER_COMBINATIONS_PSEUDOCODE, total_steps=len(frames), frames=frames, category="string",
    )


# ── Greedy (Strings) ─────────────────────────────────────────────────────────

@router.post("/string/greedy/partition-labels", response_model=AlgorithmResponse)
def partition_labels(req: AlgorithmRequest):
    s = req.string_input or "ababcbacadefegdehijhklij"
    frames = partition_labels_steps(s)
    return AlgorithmResponse(
        algorithm="Greedy", problem="Partition Labels",
        description="Partition string so each letter appears in at most one part.",
        pseudocode=PARTITION_LABELS_PSEUDOCODE, total_steps=len(frames), frames=frames, category="string",
    )


# ══════════════════════════════════════════════════════════════════════════════
# LEGACY ENDPOINTS (keeping existing ones for backward compat)
# ══════════════════════════════════════════════════════════════════════════════

@router.post("/sliding-window/longest-unique", response_model=AlgorithmResponse)
def longest_unique(req: AlgorithmRequest):
    frames = longest_unique_steps(req.array)
    return AlgorithmResponse(
        algorithm="Sliding Window", problem="Longest Subarray Without Repeating",
        description="Find the longest subarray with all unique elements.",
        pseudocode=LONGEST_UNIQUE_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )

@router.post("/prefix-sum/range-sum", response_model=AlgorithmResponse)
def range_sum(req: AlgorithmRequest):
    frames = range_sum_steps(req.array, left_q=1, right_q=len(req.array) - 2)
    return AlgorithmResponse(
        algorithm="Prefix Sum", problem="Range Sum Query",
        description="Precompute prefix sums for O(1) range queries.",
        pseudocode=RANGE_SUM_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )

@router.post("/binary-search/find-min-rotated", response_model=AlgorithmResponse)
def find_min_rotated(req: AlgorithmRequest):
    frames = find_min_rotated_steps(req.array)
    return AlgorithmResponse(
        algorithm="Binary Search", problem="Find Min in Rotated Sorted Array",
        description="Find the minimum element in a rotated sorted array.",
        pseudocode=FIND_MIN_ROTATED_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )

@router.post("/kadanes/max-product", response_model=AlgorithmResponse)
def max_product(req: AlgorithmRequest):
    frames = max_product_steps(req.array)
    return AlgorithmResponse(
        algorithm="Kadane's Algorithm", problem="Maximum Product Subarray",
        description="Find the contiguous subarray with the largest product.",
        pseudocode=MAX_PRODUCT_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )

@router.post("/sorting/bubble-sort", response_model=AlgorithmResponse)
def bubble_sort(req: AlgorithmRequest):
    frames = bubble_sort_steps(req.array)
    return AlgorithmResponse(
        algorithm="Sorting", problem="Bubble Sort",
        description="Repeatedly swap adjacent out-of-order elements.",
        pseudocode=BUBBLE_SORT_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )

@router.post("/sorting/merge-sort", response_model=AlgorithmResponse)
def merge_sort(req: AlgorithmRequest):
    frames = merge_sort_steps(req.array)
    return AlgorithmResponse(
        algorithm="Sorting", problem="Merge Sort",
        description="Divide, sort halves, merge. O(n log n).",
        pseudocode=MERGE_SORT_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )

@router.post("/sorting/quick-sort", response_model=AlgorithmResponse)
def quick_sort(req: AlgorithmRequest):
    frames = quick_sort_steps(req.array)
    return AlgorithmResponse(
        algorithm="Sorting", problem="Quick Sort",
        description="Pick pivot, partition, recurse. O(n log n) average.",
        pseudocode=QUICK_SORT_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )

@router.post("/dutch-flag/sort-colors", response_model=AlgorithmResponse)
def sort_colors(req: AlgorithmRequest):
    frames = sort_colors_steps(req.array)
    return AlgorithmResponse(
        algorithm="Dutch National Flag", problem="Sort Colors",
        description="Sort 0s, 1s, 2s in one pass using three pointers.",
        pseudocode=SORT_COLORS_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )

@router.post("/dutch-flag/move-zeroes", response_model=AlgorithmResponse)
def move_zeroes_legacy(req: AlgorithmRequest):
    frames = move_zeroes_steps(req.array)
    return AlgorithmResponse(
        algorithm="Dutch National Flag", problem="Move Zeroes",
        description="Move all zeros to end while maintaining order.",
        pseudocode=MOVE_ZEROES_PSEUDOCODE, total_steps=len(frames), frames=frames, category="array",
    )
