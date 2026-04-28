"""
Matrix Pattern (2D Arrays)
  Problem 1: Spiral Matrix (LeetCode #54)
  Problem 2: Set Matrix Zeroes (LeetCode #73)

Note: We flatten the 2D matrix into 1D for visualization,
storing the matrix dimensions in extra metadata.
"""
from models.schemas import ArrayFrame


# ─────────────────────────────────────────────
# Problem 1 – Spiral Matrix (LeetCode #54)
# ─────────────────────────────────────────────
SPIRAL_MATRIX_PSEUDOCODE = [
    "def spiralOrder(matrix: list[list[int]]) -> list[int]:",
    "    result = []",
    "    top, bottom = 0, len(matrix) - 1",
    "    left, right = 0, len(matrix[0]) - 1",
    "    while top <= bottom and left <= right:",
    "        for i in range(left, right + 1): result.append(matrix[top][i])",
    "        top += 1",
    "        for i in range(top, bottom + 1): result.append(matrix[i][right])",
    "        right -= 1",
    "        if top <= bottom:",
    "            for i in range(right, left - 1, -1): result.append(matrix[bottom][i])",
    "            bottom -= 1",
    "        if left <= right:",
    "            for i in range(bottom, top - 1, -1): result.append(matrix[i][left])",
    "            left += 1",
    "    return result",
]


def spiral_matrix_steps(array: list[int], cols: int = 3) -> list[ArrayFrame]:
    """array is a flattened matrix, cols specifies the number of columns."""
    n = len(array)
    rows = n // cols if cols > 0 else 1
    # Build 2D matrix
    matrix = []
    for r in range(rows):
        matrix.append(array[r * cols:(r + 1) * cols])

    flat = array[:]
    frames: list[ArrayFrame] = []
    step = 0
    result: list[int] = []
    visited: list[int] = []

    top, bottom, left, right = 0, rows - 1, 0, cols - 1

    frames.append(ArrayFrame(
        step=step, array=flat[:],
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"Matrix {rows}×{cols}. Spiral traverse: top={top}, bottom={bottom}, left={left}, right={right}.",
        code_line=2,
        extra={"result": [], "rows": rows, "cols": cols, "matrix": matrix},
    ))

    while top <= bottom and left <= right:
        # Traverse right
        for i in range(left, right + 1):
            idx = top * cols + i
            result.append(matrix[top][i])
            visited.append(idx)
            step += 1
            frames.append(ArrayFrame(
                step=step, array=flat[:],
                pointers={}, highlighted=visited[:],
                swapped=None, window=None,
                explanation=f"→ Right: matrix[{top}][{i}]={matrix[top][i]}. Result: {result}.",
                code_line=5,
                extra={"result": result[:], "rows": rows, "cols": cols, "direction": "right"},
            ))
        top += 1

        # Traverse down
        for i in range(top, bottom + 1):
            idx = i * cols + right
            result.append(matrix[i][right])
            visited.append(idx)
            step += 1
            frames.append(ArrayFrame(
                step=step, array=flat[:],
                pointers={}, highlighted=visited[:],
                swapped=None, window=None,
                explanation=f"↓ Down: matrix[{i}][{right}]={matrix[i][right]}. Result: {result}.",
                code_line=7,
                extra={"result": result[:], "rows": rows, "cols": cols, "direction": "down"},
            ))
        right -= 1

        # Traverse left
        if top <= bottom:
            for i in range(right, left - 1, -1):
                idx = bottom * cols + i
                result.append(matrix[bottom][i])
                visited.append(idx)
                step += 1
                frames.append(ArrayFrame(
                    step=step, array=flat[:],
                    pointers={}, highlighted=visited[:],
                    swapped=None, window=None,
                    explanation=f"← Left: matrix[{bottom}][{i}]={matrix[bottom][i]}. Result: {result}.",
                    code_line=10,
                    extra={"result": result[:], "rows": rows, "cols": cols, "direction": "left"},
                ))
            bottom -= 1

        # Traverse up
        if left <= right:
            for i in range(bottom, top - 1, -1):
                idx = i * cols + left
                result.append(matrix[i][left])
                visited.append(idx)
                step += 1
                frames.append(ArrayFrame(
                    step=step, array=flat[:],
                    pointers={}, highlighted=visited[:],
                    swapped=None, window=None,
                    explanation=f"↑ Up: matrix[{i}][{left}]={matrix[i][left]}. Result: {result}.",
                    code_line=13,
                    extra={"result": result[:], "rows": rows, "cols": cols, "direction": "up"},
                ))
            left += 1

    step += 1
    frames.append(ArrayFrame(
        step=step, array=flat[:],
        pointers={}, highlighted=visited[:],
        swapped=None, window=None,
        explanation=f"✅ Spiral order: {result}.",
        code_line=15,
        extra={"result": result, "rows": rows, "cols": cols},
    ))
    return frames


# ─────────────────────────────────────────────
# Problem 2 – Set Matrix Zeroes (LeetCode #73)
# ─────────────────────────────────────────────
SET_MATRIX_ZEROES_PSEUDOCODE = [
    "def setZeroes(matrix: list[list[int]]) -> None:",
    "    rows, cols = len(matrix), len(matrix[0])",
    "    zero_rows, zero_cols = set(), set()",
    "    # Pass 1: find zeroes",
    "    for r in range(rows):",
    "        for c in range(cols):",
    "            if matrix[r][c] == 0:",
    "                zero_rows.add(r); zero_cols.add(c)",
    "    # Pass 2: set zeroes",
    "    for r in range(rows):",
    "        for c in range(cols):",
    "            if r in zero_rows or c in zero_cols:",
    "                matrix[r][c] = 0",
]


def set_matrix_zeroes_steps(array: list[int], cols: int = 3) -> list[ArrayFrame]:
    n = len(array)
    rows = n // cols if cols > 0 else 1
    arr = array[:]
    frames: list[ArrayFrame] = []
    step = 0

    zero_rows: set[int] = set()
    zero_cols: set[int] = set()

    frames.append(ArrayFrame(
        step=step, array=arr[:],
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"Matrix {rows}×{cols}. Find all zeroes, then set entire row/col to zero.",
        code_line=1,
        extra={"rows": rows, "cols": cols},
    ))

    # Pass 1: find zeroes
    for r in range(rows):
        for c in range(cols):
            idx = r * cols + c
            if arr[idx] == 0:
                zero_rows.add(r)
                zero_cols.add(c)
                step += 1
                frames.append(ArrayFrame(
                    step=step, array=arr[:],
                    pointers={}, highlighted=[idx],
                    swapped=None, window=None,
                    explanation=f"Found zero at matrix[{r}][{c}]. Mark row {r} and col {c}.",
                    code_line=7,
                    extra={"zeroRows": sorted(zero_rows), "zeroCols": sorted(zero_cols), "rows": rows, "cols": cols},
                ))

    # Pass 2: set zeroes
    modified: list[int] = []
    for r in range(rows):
        for c in range(cols):
            idx = r * cols + c
            if r in zero_rows or c in zero_cols:
                if arr[idx] != 0:
                    arr[idx] = 0
                    modified.append(idx)
                    step += 1
                    frames.append(ArrayFrame(
                        step=step, array=arr[:],
                        pointers={}, highlighted=modified[:],
                        swapped=None, window=None,
                        explanation=f"Set matrix[{r}][{c}] = 0 (row {r} or col {c} had a zero).",
                        code_line=12,
                        extra={"rows": rows, "cols": cols},
                    ))

    step += 1
    frames.append(ArrayFrame(
        step=step, array=arr[:],
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"✅ Matrix zeroes set. Rows {sorted(zero_rows)} and cols {sorted(zero_cols)} are now all zero.",
        code_line=12,
        extra={"rows": rows, "cols": cols},
    ))
    return frames
