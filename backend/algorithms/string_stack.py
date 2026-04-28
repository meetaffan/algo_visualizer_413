"""
Stack-Based Pattern (Strings)
  Problem 1: Valid Parentheses (LeetCode #20)
  Problem 2: Decode String (LeetCode #394)
"""
from models.schemas import ArrayFrame

VALID_PARENTHESES_PSEUDOCODE = [
    "def isValid(s: str) -> bool:",
    "    stack = []",
    "    pairs = {')': '(', ']': '[', '}': '{'}",
    "    for c in s:",
    "        if c in pairs:",
    "            if not stack or stack[-1] != pairs[c]: return False",
    "            stack.pop()",
    "        else: stack.append(c)",
    "    return len(stack) == 0",
]

def valid_parentheses_steps(s: str) -> list[ArrayFrame]:
    chars = list(s)
    frames: list[ArrayFrame] = []
    step = 0
    stack: list[str] = []
    pairs = {')': '(', ']': '[', '}': '{'}

    frames.append(ArrayFrame(
        step=step, array=list(range(len(chars))),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"Check if \"{s}\" has valid parentheses.",
        code_line=1, string_array=chars[:],
        extra={"stack": []},
    ))

    for i, c in enumerate(chars):
        step += 1
        if c in pairs:
            if not stack or stack[-1] != pairs[c]:
                frames.append(ArrayFrame(
                    step=step, array=list(range(len(chars))),
                    pointers={"i": i}, highlighted=[i],
                    swapped=None, window=None,
                    explanation=f"❌ '{c}' has no matching opener. Invalid!",
                    code_line=5, string_array=chars[:],
                    extra={"stack": stack[:]},
                ))
                return frames
            stack.pop()
            frames.append(ArrayFrame(
                step=step, array=list(range(len(chars))),
                pointers={"i": i}, highlighted=[i],
                swapped=None, window=None,
                explanation=f"'{c}' matches. Pop stack.",
                code_line=6, string_array=chars[:],
                extra={"stack": stack[:]},
            ))
        else:
            stack.append(c)
            frames.append(ArrayFrame(
                step=step, array=list(range(len(chars))),
                pointers={"i": i}, highlighted=[i],
                swapped=None, window=None,
                explanation=f"Push '{c}' onto stack.",
                code_line=7, string_array=chars[:],
                extra={"stack": stack[:]},
            ))

    step += 1
    valid = len(stack) == 0
    frames.append(ArrayFrame(
        step=step, array=list(range(len(chars))),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"{'✅ Valid!' if valid else '❌ Stack not empty: ' + str(stack)}",
        code_line=8, string_array=chars[:],
        extra={"stack": stack[:], "valid": valid},
    ))
    return frames

DECODE_STRING_PSEUDOCODE = [
    "def decodeString(s: str) -> str:",
    "    stack = []",
    "    curr_str = ''",
    "    curr_num = 0",
    "    for c in s:",
    "        if c.isdigit(): curr_num = curr_num * 10 + int(c)",
    "        elif c == '[':",
    "            stack.append((curr_str, curr_num))",
    "            curr_str, curr_num = '', 0",
    "        elif c == ']':",
    "            prev_str, num = stack.pop()",
    "            curr_str = prev_str + curr_str * num",
    "        else: curr_str += c",
    "    return curr_str",
]

def decode_string_steps(s: str) -> list[ArrayFrame]:
    chars = list(s)
    frames: list[ArrayFrame] = []
    step = 0
    stack: list[tuple[str, int]] = []
    curr_str = ''
    curr_num = 0

    frames.append(ArrayFrame(
        step=step, array=list(range(len(chars))),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"Decode \"{s}\".",
        code_line=1, string_array=chars[:],
        extra={"currStr": "", "stack": []},
    ))

    for i, c in enumerate(chars):
        step += 1
        if c.isdigit():
            curr_num = curr_num * 10 + int(c)
            frames.append(ArrayFrame(
                step=step, array=list(range(len(chars))),
                pointers={"i": i}, highlighted=[i],
                swapped=None, window=None,
                explanation=f"Digit '{c}': curr_num={curr_num}.",
                code_line=5, string_array=chars[:],
                extra={"currStr": curr_str, "currNum": curr_num, "stack": [list(t) for t in stack]},
            ))
        elif c == '[':
            stack.append((curr_str, curr_num))
            curr_str, curr_num = '', 0
            frames.append(ArrayFrame(
                step=step, array=list(range(len(chars))),
                pointers={"i": i}, highlighted=[i],
                swapped=None, window=None,
                explanation=f"'[': push to stack, reset curr.",
                code_line=7, string_array=chars[:],
                extra={"currStr": curr_str, "stack": [list(t) for t in stack]},
            ))
        elif c == ']':
            prev_str, num = stack.pop()
            curr_str = prev_str + curr_str * num
            frames.append(ArrayFrame(
                step=step, array=list(range(len(chars))),
                pointers={"i": i}, highlighted=[i],
                swapped=None, window=None,
                explanation=f"']': pop, repeat {num}x -> \"{curr_str}\".",
                code_line=11, string_array=chars[:],
                extra={"currStr": curr_str, "stack": [list(t) for t in stack]},
            ))
        else:
            curr_str += c
            frames.append(ArrayFrame(
                step=step, array=list(range(len(chars))),
                pointers={"i": i}, highlighted=[i],
                swapped=None, window=None,
                explanation=f"Char '{c}': curr_str=\"{curr_str}\".",
                code_line=12, string_array=chars[:],
                extra={"currStr": curr_str},
            ))

    step += 1
    frames.append(ArrayFrame(
        step=step, array=list(range(len(chars))),
        pointers={}, highlighted=[], swapped=None, window=None,
        explanation=f"✅ Decoded: \"{curr_str}\".",
        code_line=13, string_array=chars[:],
        extra={"result": curr_str},
    ))
    return frames
