"""
Greedy Pattern (Strings)
  Problem: Partition Labels (LeetCode #763)
"""
from models.schemas import ArrayFrame

PARTITION_LABELS_PSEUDOCODE = [
    "def partitionLabels(s: str) -> list[int]:",
    "    last = {c: i for i, c in enumerate(s)}",
    "    start = end = 0",
    "    result = []",
    "    for i, c in enumerate(s):",
    "        end = max(end, last[c])",
    "        if i == end:",
    "            result.append(end - start + 1)",
    "            start = i + 1",
    "    return result",
]

def partition_labels_steps(s: str) -> list[ArrayFrame]:
    chars = list(s)
    n = len(chars)
    frames: list[ArrayFrame] = []
    step = 0
    last = {c: i for i, c in enumerate(s)}
    start = end = 0
    result: list[int] = []

    frames.append(ArrayFrame(
        step=step, array=list(range(n)),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"Partition \"{s}\" so each letter appears in at most one part.",
        code_line=1, string_array=chars[:],
        extra={"last": last, "result": []},
    ))

    for i, c in enumerate(chars):
        end = max(end, last[c])
        step += 1

        if i == end:
            result.append(end - start + 1)
            frames.append(ArrayFrame(
                step=step, array=list(range(n)),
                pointers={"start": start, "end": end},
                highlighted=list(range(start, end + 1)),
                swapped=None, window=[start, end],
                explanation=f"i={i} == end={end}. Partition [{start}..{end}] size {end-start+1}. Partitions: {result}.",
                code_line=7, string_array=chars[:],
                extra={"result": result[:]},
            ))
            start = i + 1
        else:
            frames.append(ArrayFrame(
                step=step, array=list(range(n)),
                pointers={"i": i, "end": end},
                highlighted=list(range(start, i + 1)),
                swapped=None, window=[start, end],
                explanation=f"'{c}' last at {last[c]}. end={end}. Continue expanding.",
                code_line=5, string_array=chars[:],
                extra={"result": result[:]},
            ))

    step += 1
    frames.append(ArrayFrame(
        step=step, array=list(range(n)),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"✅ Partitions: {result} (sizes sum to {sum(result)}).",
        code_line=8, string_array=chars[:],
        extra={"result": result},
    ))
    return frames
