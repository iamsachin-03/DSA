class Solution:
  def decodeString(self, encoded_string: str) -> str:
    # ============================================================
    # 🧠 BRUTE FORCE (RECURSIVE IDEA) — (NOT USED)
    # ------------------------------------------------------------
    # Idea:
    # - Whenever we see k[...], recursively decode inside brackets
    # - Repeat decoded substring k times
    #
    # Problem:
    # - Managing nested brackets becomes tricky
    # - Requires recursion + careful index handling
    #
    # Time: O(n^2) (due to repeated string concatenation)
    # Space: O(n) recursion stack
    # ============================================================


    # ============================================================
    # 🚀 OPTIMAL SOLUTION (STACK BASED)
    # ------------------------------------------------------------
    # Intuition:
    # - Use stack to handle nested patterns
    # - Build current string until ']' comes
    #
    # When we see:
    # - digit → build number (repeat count)
    # - '[' → push (current_string, repeat_count)
    # - ']' → pop and expand
    #
    # Example:
    # "3[a2[c]]"
    # Step-by-step:
    # push ( "", 3 )
    # push ( "a", 2 )
    # build "c"
    # expand → "acc"
    # expand → "accaccacc"
    #
    # Time: O(n)
    # Space: O(n)
    # ============================================================

    stack = []          # stores (previous_string, repeat_count)
    current_string = ""
    repeat_count = 0

    for char in encoded_string:

        # --------------------------------------------------------
        # If digit → build full number (handles multi-digit)
        # --------------------------------------------------------
        if char.isdigit():
            repeat_count = repeat_count * 10 + int(char)

        # --------------------------------------------------------
        # If '[' → push current state and reset
        # --------------------------------------------------------
        elif char == '[':
            stack.append((current_string, repeat_count))
            current_string = ""
            repeat_count = 0

        # --------------------------------------------------------
        # If ']' → pop and expand
        # --------------------------------------------------------
        elif char == ']':
            previous_string, count = stack.pop()
            current_string = previous_string + current_string * count

        # --------------------------------------------------------
        # If character → just append
        # --------------------------------------------------------
        else:
            current_string += char

    return current_string