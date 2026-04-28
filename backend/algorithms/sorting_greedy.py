"""
Sorting + Greedy Pattern (Arrays)
  Problem 1: Merge Intervals
  Problem 2: Meeting Rooms
"""
from models.schemas import ArrayFrame


# ─────────────────────────────────────────────
# Problem 1 – Merge Intervals (LeetCode #56)
# ─────────────────────────────────────────────
MERGE_INTERVALS_PSEUDOCODE = [
    "def merge(intervals: list[list[int]]) -> list[list[int]]:",
    "    intervals.sort(key=lambda x: x[0])",
    "    merged = [intervals[0]]",
    "    for i in range(1, len(intervals)):",
    "        if intervals[i][0] <= merged[-1][1]:",
    "            merged[-1][1] = max(merged[-1][1], intervals[i][1])",
    "        else:",
    "            merged.append(intervals[i])",
    "    return merged",
]


def merge_intervals_steps(array: list[int]) -> list[ArrayFrame]:
    """Interpret flat array as pairs: [1,3,2,6,8,10,15,18] -> [[1,3],[2,6],[8,10],[15,18]]"""
    pairs = []
    for i in range(0, len(array) - 1, 2):
        pairs.append([array[i], array[i + 1]])
    pairs.sort(key=lambda x: x[0])

    # Flatten for display
    flat = []
    for p in pairs:
        flat.extend(p)

    frames: list[ArrayFrame] = []
    step = 0
    merged: list[list[int]] = [pairs[0][:]]

    frames.append(ArrayFrame(
        step=step, array=flat[:],
        pointers={}, highlighted=[0, 1], swapped=None, window=None,
        explanation=f"Sorted intervals: {pairs}. Start merged = [{pairs[0]}].",
        code_line=2,
        extra={"merged": [p[:] for p in merged], "intervals": pairs},
    ))

    for i in range(1, len(pairs)):
        step += 1
        idx = i * 2
        if pairs[i][0] <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], pairs[i][1])
            frames.append(ArrayFrame(
                step=step, array=flat[:],
                pointers={"i": idx}, highlighted=[idx, idx + 1],
                swapped=None, window=None,
                explanation=(
                    f"Interval {pairs[i]} overlaps with {merged[-1]} (start {pairs[i][0]} ≤ end {merged[-1][1]}). "
                    f"Merge → {merged[-1]}."
                ),
                code_line=5,
                extra={"merged": [p[:] for p in merged]},
            ))
        else:
            merged.append(pairs[i][:])
            frames.append(ArrayFrame(
                step=step, array=flat[:],
                pointers={"i": idx}, highlighted=[idx, idx + 1],
                swapped=None, window=None,
                explanation=f"Interval {pairs[i]} doesn't overlap. Add to merged.",
                code_line=7,
                extra={"merged": [p[:] for p in merged]},
            ))

    step += 1
    frames.append(ArrayFrame(
        step=step, array=flat[:],
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"✅ Merged intervals: {merged}.",
        code_line=8,
        extra={"merged": merged},
    ))
    return frames


# ─────────────────────────────────────────────
# Problem 2 – Meeting Rooms (LeetCode #252)
# ─────────────────────────────────────────────
MEETING_ROOMS_PSEUDOCODE = [
    "def canAttendMeetings(intervals: list[list[int]]) -> bool:",
    "    intervals.sort(key=lambda x: x[0])",
    "    for i in range(1, len(intervals)):",
    "        if intervals[i][0] < intervals[i-1][1]:",
    "            return False  # overlap found",
    "    return True",
]


def meeting_rooms_steps(array: list[int]) -> list[ArrayFrame]:
    """Interpret flat array as pairs."""
    pairs = []
    for i in range(0, len(array) - 1, 2):
        pairs.append([array[i], array[i + 1]])
    pairs.sort(key=lambda x: x[0])

    flat = []
    for p in pairs:
        flat.extend(p)

    frames: list[ArrayFrame] = []
    step = 0

    frames.append(ArrayFrame(
        step=step, array=flat[:],
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"Sorted meetings: {pairs}. Check for overlaps.",
        code_line=1,
        extra={"intervals": pairs},
    ))

    for i in range(1, len(pairs)):
        step += 1
        idx = i * 2
        prev_idx = (i - 1) * 2
        if pairs[i][0] < pairs[i - 1][1]:
            frames.append(ArrayFrame(
                step=step, array=flat[:],
                pointers={"i": idx},
                highlighted=[prev_idx, prev_idx + 1, idx, idx + 1],
                swapped=None, window=None,
                explanation=(
                    f"❌ Overlap! Meeting {pairs[i]} starts at {pairs[i][0]} "
                    f"before meeting {pairs[i-1]} ends at {pairs[i-1][1]}. Cannot attend all."
                ),
                code_line=4,
                extra={"canAttend": False},
            ))
            return frames
        else:
            frames.append(ArrayFrame(
                step=step, array=flat[:],
                pointers={"i": idx},
                highlighted=[prev_idx, prev_idx + 1, idx, idx + 1],
                swapped=None, window=None,
                explanation=f"No overlap: {pairs[i-1]} ends at {pairs[i-1][1]} ≤ {pairs[i]} starts at {pairs[i][0]}.",
                code_line=3,
                extra={"canAttend": True},
            ))

    step += 1
    frames.append(ArrayFrame(
        step=step, array=flat[:],
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation="✅ No overlaps found. Can attend all meetings!",
        code_line=5,
        extra={"canAttend": True},
    ))
    return frames
