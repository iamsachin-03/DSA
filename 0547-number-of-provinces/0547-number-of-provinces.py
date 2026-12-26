# ==============================================================================
# REFRAME THE PROBLEM:
#   Cities = nodes
#   Direct connections = edges
#   Province = connected component
#
# "How many provinces?" = "How many connected components?"
#
# INTUITION:
#   If we start a DFS/BFS from any unvisited city, it will
#   visit ALL cities in that province (directly + indirectly
#   connected). That's exactly one province.
#
#   Then we look for the next UNVISITED city → start another
#   DFS → that's another province. And so on.
#
#   provinces = number of times we need to start a fresh DFS
#               (i.e. number of unvisited nodes when outer loop runs)
#
# EXAMPLE:
#   isConnected = [[1,1,0],
#                  [1,1,0],
#                  [0,0,1]]
#
#   Start DFS from city 0 → visits 0 and 1 (connected) → province 1
#   City 2 still unvisited → start DFS from 2 → province 2
#   Total: 2 provinces ✓
#
# INPUT FORMAT NOTE:
#   Given as adjacency MATRIX (n×n), not adjacency list.
#   isConnected[i][j] = 1 means edge between i and j.
#   We read neighbors by scanning row i for 1s.
#
# TIME : O(V²) — must scan each row to find neighbors
# SPACE: O(V)  — visited array + recursion stack
# =============================================================================

from typing import List

class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        visited = [False] * n  # visited[i] = True if city i explored
        provinces = 0          # count of connected components

        # ── DFS: explore all cities in one province ────────────
        def dfs(city):
            visited[city] = True

            # Scan the entire row to find neighbors
            # (adjacency matrix: row i has 1s wherever city i connects)
            for neighbor in range(n):
                if isConnected[city][neighbor] == 1 and not visited[neighbor]:
                    dfs(neighbor)  # go deeper into this province

        # ── Outer loop: find each unvisited city = new province ─
        for city in range(n):
            if not visited[city]:
                # This city hasn't been reached by any previous DFS
                # → it belongs to a NEW province
                dfs(city)       # explore and mark entire province
                provinces += 1  # count it

        return provinces