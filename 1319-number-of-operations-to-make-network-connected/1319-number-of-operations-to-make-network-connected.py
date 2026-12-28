class DisjointSet:
    """
    ============================================================
    DSU (Disjoint Set Union)
    ============================================================
    """
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, node):
        """
        Path Compression
        """
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])

        return self.parent[node]

    def union(self, u, v):
        """
        Union By Size
        Returns:
            True  -> Union happened
            False -> Already connected (extra cable)
        """

        pu = self.find(u)
        pv = self.find(v)

        if pu == pv:
            return False

        if self.size[pu] < self.size[pv]:
            pu, pv = pv, pu

        self.parent[pv] = pu
        self.size[pu] += self.size[pv]

        return True

class Solution:
    def makeConnected(self, n, connections):
        """
        ============================================================
        🧠 INTUITION BUILDING
        ============================================================
        We have n computers
        Goal --> Make ALL computers connected.

        We CAN remove existing cables and reconnect them somewhere else.
        ------------------------------------------------------------
        🎯 FIRST QUESTION
        ------------------------------------------------------------
        Can we always connect all computers? NO.
        To connect n computers, minimum cables required = n - 1

        Example:
            4 computers
            Need at least 3 cables

        If cables < n-1 --> Impossible
        Return -1 immediately.
        ------------------------------------------------------------
        ❌ BRUTE FORCE (GRAPH DFS)
        ============================================================
        INTUITION:
        ----------
        Build graph.

        Count connected components using DFS.
        If total cables < n-1
            return -1

        Otherwise,
        If components = k

        We need = k-1
        cables to connect them.

        WHY?
        Connecting two components
        reduces component count by one.
        Time:
            O(n + m)
        """

        # Not enough cables even theoretically
        if len(connections) < n - 1:
            return -1

        graph = [[] for _ in range(n)]

        for u, v in connections:
            graph[u].append(v)
            graph[v].append(u)

        visited = [False] * n

        def dfs(node):
            visited[node] = True
            for nei in graph[node]:
                if not visited[nei]:
                    dfs(nei)

        components = 0
        for i in range(n):
            if not visited[i]:
                components += 1
                dfs(i)

        # Uncomment for brute
        # return components - 1

        """
        ============================================================
        🚀 OPTIMAL (DSU)
        ============================================================
        🧠 BIG OBSERVATION
        ============================================================
        While processing edges:

        If two computers already belong to SAME component, this cable is EXTRA.
        It can later be reused.
        Example:

            0-----1
             \   /
               2

        Third edge forms cycle.
        Remove it anytime.
        Reuse elsewhere.
        ------------------------------------------------------------
        PROCESS
        ------------------------------------------------------------
        1. Union every cable.
        2. If union fails
            extraCable++
        3. Count connected components.
        Suppose
            components = k
        Needed cables
            k-1
        If
            extraCable >= k-1
        possible
        else
            impossible
        """

        dsu = DisjointSet(n)
        extra_cables = 0

        for u, v in connections:
            if not dsu.union(u, v):
                extra_cables += 1

        parents = set()

        for i in range(n):
            parents.add(dsu.find(i))

        components = len(parents)
        needed = components - 1

        if extra_cables >= needed:
            return needed
        
        return -1
            