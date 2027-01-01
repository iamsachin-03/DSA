# ============================================================
# PROBLEM: Find All Safe Nodes (Leetcode 802)
# ============================================================
# WHAT IS A SAFE NODE?
#   A node is SAFE if ALL paths from it eventually reach a terminal node (no outgoing edges).
#
#   UNSAFE = part of a cycle OR can reach a cycle
#   SAFE   = cannot reach any cycle, ever
#
# KEY INSIGHT — REVERSE THE GRAPH + KAHN'S:
#   Terminal nodes (out_degree = 0) are trivially safe.
#   Any node whose ALL neighbors are safe → it is also safe.
#
#   This "safety propagating backwards" maps perfectly to Kahn's!
#
# WHY REVERSE THE GRAPH?
#   Original:  "can node u escape to safety?"   → hard to answer forward
#   Reversed:  "which nodes can terminal nodes reach backwards?"
#
#   In reversed graph, terminal nodes become the SOURCE of safety.
#   Safety flows outward from them via reversed edges.
#
#   Original edge:  u → v
#   Reversed edge:  v → u
#   Meaning: "when v is confirmed safe, it can notify u"
#
# out_degree[u] = number of outgoing edges from u in ORIGINAL graph
#   = number of neighbors u is "waiting on" to be confirmed safe
#   When out_degree[u] drops to 0 → all of u's exits are safe → u is safe
#
# TIME:  O(V + E)
# SPACE: O(V + E)
# ============================================================

from collections import deque
from typing import List

class Solution:
    def eventualSafeNodes(self, graph: List[List[int]]) -> List[int]:
        n = len(graph)

        # ── Step 1: Build reversed graph + out_degree ─────────
        reversed_adj = [[] for _ in range(n)]
        out_degree = [0] * n

        for u in range(n):
            for v in graph[u]:
                # Original graph has edge u → v
                # Reversed graph has edge v → u
                # So when v is confirmed safe, it notifies u via reversed_adj
                reversed_adj[v].append(u)

                # Count how many neighbors u is waiting on
                # u becomes safe only when this count reaches 0
                out_degree[u] += 1

        # Visual example:
        # graph[u] = [v1, v2, v3]  →  out_degree[u] = 3
        # reversed_adj[v1].append(u) → v1 notifies u when v1 is safe
        # reversed_adj[v2].append(u) → v2 notifies u when v2 is safe
        # reversed_adj[v3].append(u) → v3 notifies u when v3 is safe
        # all 3 notify u → out_degree[u] = 0 → u is safe ✓

        # ── Step 2: Seed queue with terminal nodes ─────────────
        # Terminal = out_degree 0 = no outgoing edges = trivially safe
        # These are the starting points of safety propagation
        queue = deque()
        for i in range(n):
            if out_degree[i] == 0:
                queue.append(i)

        # ── Step 3: BFS — propagate safety backwards ──────────
        safe = [False] * n

        while queue:
            node = queue.popleft()
            safe[node] = True  # confirmed safe

            # Notify all original predecessors of this node
            # (nodes that had an edge TO this node originally)
            for predecessor in reversed_adj[node]:
                # predecessor's one neighbor (this node) is now safe
                out_degree[predecessor] -= 1

                # All of predecessor's neighbors are safe
                # → predecessor itself is now safe
                if out_degree[predecessor] == 0:
                    queue.append(predecessor)

        # ── Step 4: Collect safe nodes in sorted order ─────────
        # Nodes never added to queue = stuck in/leading to cycle = unsafe
        return [i for i in range(n) if safe[i]]