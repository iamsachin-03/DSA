# ============================================================
# REFRAME THE PROBLEM:
#   We want land cells that CANNOT reach the boundary.
#   Equivalently: land cells NOT connected to any boundary cell.
#
# KEY INSIGHT — REVERSE THINKING:
#   Instead of asking "which cells can't reach boundary?"
#   Ask "which cells CAN reach boundary?" → mark them → rest is answer.
#
#   Any land cell ON the boundary can trivially walk off.
#   Any land cell CONNECTED to a boundary land cell can also walk off.
#
#   So: start DFS/BFS from all boundary '1' cells,
#       mark/sink everything reachable from them.
#   Whatever '1' remains = enclosed = count it.
#
# ALGORITHM:
#   1. Find all '1's on the 4 edges of grid
#   2. DFS from each → sink all connected land (mark as visited)
#   3. Count remaining '1's in grid → those are enclosed
#
# THIS IS THE SAME "SINK" TRICK FROM NUMBER OF ISLANDS:
#   Number of Islands  → count how many times we sink
#   Enclaves           → sink boundary-connected first,
#                        then count what's left
#
# TIME:  O(m × n)
# SPACE: O(m × n)  recursion stack worst case
# ============================================================

from typing import List

class Solution:
    def numEnclaves(self, grid):
        m = len(grid)
        n = len(grid[0])

        # ── DFS: sink all land connected to (r, c) ────────────
        def dfs(r, c):
            if r < 0 or r >= m or c < 0 or c >= n or grid[r][c] != 1:
                return
            grid[r][c] = 0  # sink: mark as visited / not land anymore
            dfs(r - 1, c)
            dfs(r + 1, c)
            dfs(r, c - 1)
            dfs(r, c + 1)

        # ── Step 1: Sink all boundary-connected land ───────────
        # Walk all 4 edges of the grid and DFS from any '1' found

        for r in range(m):
            for c in range(n):
                # Only process cells ON the boundary
                if r == 0 or r == m - 1 or c == 0 or c == n - 1:
                    if grid[r][c] == 1:
                        dfs(r, c)  # sink entire island connected to boundary

        # ── Step 2: Count remaining '1's = enclosed land ──────
        # Everything still '1' was never reachable from boundary
        count = 0
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    count += 1

        return count