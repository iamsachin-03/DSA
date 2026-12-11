from collections import defaultdict
class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        
        # Build the graph
        graph = defaultdict(dict)
        # print("graph1", graph)
        
        for (a, b), value in zip(equations, values):
            graph[a][b] = value
            graph[b][a] = 1 / value
        
        # print("graph", graph)
        
        # Helper function for DFS
        def dfs(current, target, visited):
            if current == target:
                return 1.0
            visited.add(current)
            
            for neighbor, weight in graph[current].items():
                if neighbor not in visited:
                    result = dfs(neighbor, target, visited)
                    if result != -1.0:
                        return weight * result
            
            return -1.0
        
        # Evaluate each query
        results = []
        
        for c, d in queries:
            if c not in graph or d not in graph:
                results.append(-1.0)
            elif c == d:
                results.append(1.0)
            else:
                results.append(dfs(c, d, set()))
        
        return results
            