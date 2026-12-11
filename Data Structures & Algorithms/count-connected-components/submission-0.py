class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visited = set()
        components = 0
        def dfs(node: int) -> None:
            if node in visited:
                return
            visited.add(node)
            for edge in edges:
                if edge[0] == node:
                    dfs(edge[1])
                if edge[1] == node:
                    dfs(edge[0])
        
        for node in range(n):
            if node not in visited:
                dfs(node)
                components += 1
        
        return components