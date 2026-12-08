# ============================================================
# REFRAME THE PROBLEM:
#   Rotting spreads from ALL rotten oranges SIMULTANEOUSLY.
#   Every minute = one "wave" of spreading.
#   Minimum minutes = minimum waves until no fresh orange left.
#
# WHY BFS, NOT DFS?
#   DFS goes deep into one path → can't model simultaneous spread.
#   BFS expands level by level → each level = one minute. ✓
#
# WHY MULTI-SOURCE BFS?
#   There are MULTIPLE rotten oranges at minute 0.
#   They all spread AT THE SAME TIME.
#   Solution: seed the queue with ALL rotten oranges at once.
#   Then BFS levels naturally represent minutes elapsed.
#
#   Single-source BFS:  one starting node
#   Multi-source BFS:   multiple starting nodes simultaneously
#   Same BFS engine, just seed queue with multiple nodes. ✓
#
# ALGORITHM:
#   1. Find all rotten oranges → seed queue
#   2. Count fresh oranges
#   3. BFS level by level (each level = 1 minute)
#      → rot adjacent fresh oranges, decrement fresh count
#   4. If fresh == 0 → return minutes elapsed
#      If fresh > 0  → some unreachable oranges → return -1
#
# TIME:  O(m × n)  every cell processed at most once
# SPACE: O(m × n)  queue size worst case
# ============================================================

from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        """
        Intuition:
        - Use BFS to simulate the spread of rotting oranges.
        - Each level in BFS corresponds to a new minute.

        Logic:
        1. Find all initially rotten oranges and push them into a queue.
        2. Count fresh oranges.
        3. Process the queue:
        - Rot adjacent fresh oranges and enqueue them.
        - Stop when no more fresh oranges remain.

        Time Complexity: O(m * n) → Every cell is visited once.
        Space Complexity: O(m * n) → Worst case storing all elements in the queue.
        """
        
        if not grid:
            return -1

        m, n = len(grid), len(grid[0])
        queue = deque()
        fresh_count = 0

        # Step 1: Initialize the queue with all rotten oranges
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    queue.append((i, j, 0))  # Store (row, col, time)
                elif grid[i][j] == 1:
                    fresh_count += 1

        # If no fresh oranges exist, return 0 immediately
        if fresh_count == 0:
            return 0

        directions = [(1,0), (-1,0), (0,1), (0,-1)]  # Right, Left, Up, Down
        minutes = 0

        # Step 2: BFS Traversal
        while queue:
            r, c, minutes = queue.popleft()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                    grid[nr][nc] = 2  # Rot the fresh orange
                    fresh_count -= 1
                    queue.append((nr, nc, minutes + 1))  # Push new rotten orange

        # Step 3: Check if all fresh oranges are rotten
        return minutes if fresh_count == 0 else -1


            