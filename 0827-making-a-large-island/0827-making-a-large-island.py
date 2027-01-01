class Solution:
    def largestIsland(self, grid):
        """
        ============================================================
        🧠 INTUITION BUILDING
        ============================================================
        We are allowed to change ONLY ONE 0 into 1.
        Goal: Find the maximum possible island size.
        ------------------------------------------------------------
        🎯 FIRST THOUGHT
        ------------------------------------------------------------
        Every 0 is a possible candidate.
        Question:
            "If I convert THIS 0 into 1, what island size will I get?"

        So we can try every zero.
        ============================================================
        ❌ BRUTE FORCE
        ============================================================
        INTUITION:
        ----------
        For every cell containing 0:
            1. Change it to 1.
            2. Run DFS/BFS to compute largest island.
            3. Restore it back to 0.

        Finally return maximum island.
        WHY IT WORKS?
        -------------
        We literally try every possible flip.
        WHY BAD?
        --------
        Suppose grid is N x N.
        Number of zeros ≈ N²
        DFS for one attempt = O(N²)
        Total:
            O(N² * N²)
            = O(N⁴) ❌
        Too slow for N = 500.
        """
        n = len(grid)
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        '''
        def dfs(r, c, visited):
            if (r < 0 or c < 0 or r >= n or c >= n or grid[r][c] == 0 or (r,c) in visited):
                return 0
            visited.add((r,c))
            area = 1
            for dr, dc in directions:
                area += dfs(r+dr, c+dc, visited)
            return area

        ans = 0
        for i in range(n):
            for j in range(n):
                flipped = False
                if grid[i][j] == 0:
                    grid[i][j] = 1
                    flipped = True
                visited = set()
                best = 0

                for r in range(n):
                    for c in range(n):
                        if grid[r][c] == 1 and (r,c) not in visited:
                            best = max(best, dfs(r,c,visited))
                ans = max(ans, best)

                if flipped:
                    grid[i][j] = 0

        # Uncomment to run brute
        # return ans
        '''

        """
        ============================================================
        🚀 OPTIMAL
        ============================================================
        🧠 BIG OBSERVATION
        ============================================================
        In brute force, we recompute SAME islands again and again.

        Example:
            1 1 0
            1 1 0

        This island size = 4

        If we flip ANY nearby zero,
        we compute DFS of size 4 again.

        Wasteful.
        ------------------------------------------------------------
        🎯 BETTER IDEA
        ------------------------------------------------------------
        Compute EVERY island ONLY ONCE.
        Give every island a unique ID.

        Example:
            2 2 0
            2 2 0
            0 3 3

        Store:
            island_id -> area

            2 -> 4
            3 -> 2

        ------------------------------------------------------------
        THEN...
        For every zero:
        Look at its 4 neighbours.
        If neighbours belong to islands
            2
            3
            5
        New island size becomes
            1
            + area(2)
            + area(3)
            + area(5)

        IMPORTANT:
        Same island may touch from multiple directions.
        Use SET to avoid double counting.
        ============================================================
        """
        island_area = {}
        island_id = 2
        def mark_island(r, c, idx):
            """
            DFS that labels entire island
            with island id.
            Returns area.
            """
            if (r < 0 or c < 0 or r >= n or c >= n or grid[r][c] != 1):
                return 0
            grid[r][c] = idx
            area = 1
            for dr, dc in directions:
                area += mark_island(r+dr, c+dc, idx)

            return area

        """
        ------------------------------------------------------------
        Step 1: Label every island once.
        ------------------------------------------------------------
        """
        for i in range(n):
            for j in range(n):
                if grid[i][j] == 1:
                    area = mark_island(i, j, island_id)
                    island_area[island_id] = area
                    island_id += 1

        """
        Largest existing island
        (needed when grid has no zero)
        """
        answer = max(island_area.values(), default=0)

        """
        ------------------------------------------------------------
        Step 2:
        Try flipping every zero.
        ------------------------------------------------------------
        """
        for i in range(n):
            for j in range(n):
                if grid[i][j] == 0:
                    seen = set()
                    current = 1
                    for dr, dc in directions:
                        nr = i + dr
                        nc = j + dc

                        if 0 <= nr < n and 0 <= nc < n:
                            idx = grid[nr][nc]
                            if idx > 1 and idx not in seen:
                                current += island_area[idx]
                                seen.add(idx)

                    answer = max(answer, current)
        return answer
            