class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        rows, cols = len(grid), len(grid[0])
        visited = set()

        def dfs(r: int, c: int) -> int:
            if r < 0 or r >= rows or c < 0 or c >= cols or (r, c) in visited or grid[r][c] == '0':
                return 0 
            visited.add((r, c))
            for dr, dc in directions:
                dfs(r + dr, c + dc)
            return 1
        
        numIslands = 0
        for r in range(rows):
            for c in range(cols):
                numIslands += dfs(r, c)
        
        return numIslands