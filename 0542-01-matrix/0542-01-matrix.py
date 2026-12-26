# ============================================================
# PROBLEM: 01 Matrix — Distance to Nearest 0 (Leetcode 542)
# ============================================================
# REFRAME THE PROBLEM:
#   For every cell, find distance to the nearest '0'.
#   '0' cells are already at distance 0.
#   '1' cells need to find how far the closest '0' is.
#
# NAIVE APPROACH (too slow):
#   For each '1' cell, BFS/DFS to find nearest '0'.
#   O(m²n²) — way too slow for 10⁴ cells.
#
# KEY INSIGHT — REVERSE MULTI-SOURCE BFS:
#   Instead of asking each '1' "where is your nearest 0?"
#   Ask each '0' "which '1's are you closest to?" and spread outward.
#
#   Seed BFS queue with ALL '0' cells simultaneously.
#   BFS naturally expands level by level:
#     Level 0: all '0' cells → distance 0
#     Level 1: '1' cells adjacent to '0' → distance 1
#     Level 2: '1' cells adjacent to level-1 cells → distance 2
#     ...
#
#   First time BFS reaches a '1' cell = shortest distance to any '0'. ✓
#
# THIS IS MULTI-SOURCE BFS — same pattern as Rotting Oranges:
#   Rotting Oranges → all rotten oranges spread simultaneously
#   01 Matrix       → all 0-cells spread distance outward simultaneously
#
# TIME:  O(m × n)  every cell processed once
# SPACE: O(m × n)  queue + distance array
# ============================================================

from collections import deque
from typing import List

class Solution:
    def updateMatrix(self, mat: List[List[int]]) -> List[List[int]]:
        m, n = len(mat), len(mat[0])
        dist = [[float('inf')]*n for _ in range(m)]
        queue = deque()
        
        # Phase 1: seed ALL zeros simultaneously
        for r in range(m):
            for c in range(n):
                if mat[r][c] == 0:
                    dist[r][c] = 0
                    queue.append((r, c, 0))  # (r,c,dist)
        
        # Phase 2: BFS — expand wave by wave
        dirs = [(-1,0),(1,0),(0,-1),(0,1)]
        while queue:
            r, c, d = queue.popleft()
            for dr, dc in dirs:
                nr, nc = r+dr, c+dc
                if (0 <= nr < m and 0 <= nc < n and dist[nr][nc] > d + 1):
                    dist[nr][nc] = d + 1
                    queue.append((nr, nc, d+1))
        
        return dist

    # Note: dist[r][c] > d+1 acts as the visited check.
    # 0-cells are already dist=0, can't be improved.