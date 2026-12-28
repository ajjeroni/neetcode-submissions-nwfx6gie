class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxArea = 0
        ROWS, COLS = len(grid), len(grid[0])
        seen = set()

        def dfs(r,c):
            if min(r,c) < 0 or r >= ROWS or c >= COLS or grid[r][c] != 1 or (r,c) in seen:
                return 0
            
            count = 1
            seen.add((r,c))

            count += dfs(r + 1, c)
            count += dfs(r, c + 1)
            count += dfs(r - 1, c)
            count += dfs(r, c - 1)
            
            return count
            
        
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] != 1 or (r,c) in seen:
                    continue
                
                maxArea = max(maxArea, dfs(r,c))

        return maxArea

