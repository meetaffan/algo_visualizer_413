from pydantic import BaseModel
from typing import List, Optional, Dict, Any


class ArrayFrame(BaseModel):
    step: int
    array: List[int]
    pointers: Dict[str, int]          # e.g. {"left": 0, "right": 5, "mid": 2}
    highlighted: List[int]            # indices currently active / being compared
    swapped: Optional[List[int]]      # indices just swapped (for sorting)
    window: Optional[List[int]]       # [start, end] for sliding window
    explanation: str                  # human-readable description of this step
    code_line: Optional[int] = None   # pseudocode line to highlight
    extra: Optional[Dict[str, Any]] = None  # arbitrary extra info (prefix sums, etc.)
    string_array: Optional[List[str]] = None  # character array for string problems


class AlgorithmRequest(BaseModel):
    array: List[int] = []
    target: Optional[int] = None   # for search / two-sum algorithms
    k: Optional[int] = None        # for sliding-window fixed-size algorithms
    string_input: Optional[str] = None   # for string-based problems
    string_input2: Optional[str] = None  # second string input (e.g. anagram check, min window)


class AlgorithmResponse(BaseModel):
    algorithm: str
    problem: str
    description: str
    pseudocode: List[str]
    total_steps: int
    frames: List[ArrayFrame]
    category: str = "array"   # "array" or "string"
