# ============================================================
# REFRAME THE PROBLEM:
#   prerequisites[i] = [a, b] means b → a (take b before a)
#   "Can we finish all courses?" = "Is there NO cycle in this graph?"
#
#   If a cycle exists (A needs B, B needs A) → impossible.
#   If no cycle → valid topological order exists → possible.
#
# SO THIS IS EXACTLY: Cycle Detection in a Directed Graph
# TOOL: Kahn's BFS — if processed_count == numCourses → no cycle → True
#
# CASE 1 — Pure cycle, queue starts empty:
#   [[0,1],[1,0]] → 0→1→0, in_degrees both=1, queue empty
#   processed_count = 0 ≠ 2 → cycle → return False ✓
#
# CASE 2 — Mixed, cycle exists deeper:
#   Free nodes process partially, cyclic nodes stay stuck
#   processed_count < numCourses → cycle → return False ✓
#
# CASE 3 — No cycle:
#   All courses eventually unblocked, processed_count = numCourses
#   → return True ✓
#
# TIME:  O(V + E)
# SPACE: O(V + E)
# ============================================================

from collections import deque
from typing import List

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        # ── Step 1: Build adjacency list + in-degree array ────
        # edge: b → a (must take b before a)
        adj = [[] for _ in range(numCourses)]
        in_degree = [0] * numCourses

        for a, b in prerequisites:
            adj[b].append(a)   # b must come before a
            in_degree[a] += 1  # a has one more prerequisite

        # ── Step 2: Seed queue with courses that have no prerequisites
        queue = deque()
        for i in range(numCourses):
            if in_degree[i] == 0:
                queue.append(i)

        # ── Step 3: Kahn's BFS ─────────────────────────────────
        processed_count = 0

        while queue:
            course = queue.popleft()
            processed_count += 1          # this course is completable

            for next_course in adj[course]:
                in_degree[next_course] -= 1         # one prerequisite done
                if in_degree[next_course] == 0:     # all prerequisites met
                    queue.append(next_course)

        # ── Step 4: All courses completable? ──────────────────
        return processed_count == numCourses