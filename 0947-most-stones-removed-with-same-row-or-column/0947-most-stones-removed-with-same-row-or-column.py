class DisjointSet:
    """
    ============================================================
    DSU (Union Find)
    ============================================================
    """

    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, node):
        # Path Compression
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])

        return self.parent[node]

    def union(self, u, v):
        pu = self.find(u)
        pv = self.find(v)

        if pu == pv:
            return

        # Union by Size
        if self.size[pu] < self.size[pv]:
            pu, pv = pv, pu

        self.parent[pv] = pu
        self.size[pu] += self.size[pv]

class Solution:
    def removeStones(self, stones):
        """
        ============================================================
        🧠 INTUITION BUILDING
        ============================================================
        Initially most people think:
            "Which stone should I remove first?"
        ❌ Wrong way of thinking.
        ------------------------------------------------------------
        🎯 BETTER QUESTION
        ------------------------------------------------------------
        Which stones can NEVER be removed?
        Observe:
        If two stones share a row/column,
        one of them can always be removed.

        Example
            X ---- X ---- X
        Remove right
        Remove middle
        Left one remains.
        ------------------------------------------------------------
        BIG OBSERVATION
        ------------------------------------------------------------
        In every connected group,
            ALL stones can be removed EXCEPT ONE.
        Example
            o -- o -- o
        Remove 2 stones.
        One survives.
        ------------------------------------------------------------
        Therefore
        Answer = Total Stones - Number of Connected Components
        ============================================================
        ❌ BRUTE FORCE
        ============================================================
        INTUITION
        ----------
        Build graph.
        Edge exists if same row OR same column
        Then run DFS.
        Count connected components.
        Answer = n - components

        WHY BAD?
        Building graph --  O(n²)
        DFS -- O(n²)
        Total -- O(n²)
        """

        n = len(stones)
        graph = [[] for _ in range(n)]

        # Build graph
        for i in range(n):
            for j in range(i + 1, n):
                if (stones[i][0] == stones[j][0] or stones[i][1] == stones[j][1]):
                    graph[i].append(j)
                    graph[j].append(i)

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
        # return n - components

        """
        ============================================================
        🚀 OPTIMAL (DSU)
        ============================================================
        INTUITION
        ----------
        Instead of explicitly building graph, whenever two stones share row OR share column
        simply UNION them.

        After processing all pairs,
        each DSU parent represents ONE connected component.

        Answer = 
        total stones - components

        WHY DSU?
        We only care whether two stones belong to same connected component.
        DSU answers that efficiently.
        """

        dsu = DisjointSet(n)

        for i in range(n):
            for j in range(i + 1, n):
                if (stones[i][0] == stones[j][0] or stones[i][1] == stones[j][1]):
                    dsu.union(i, j)

        parents = set()

        for i in range(n):
            parents.add(dsu.find(i))

        components = len(parents)

        return n - components