
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        count = 0
        seen = set()
        ROWS, COLS = len(grid), len(grid[0])

        def dfs(r, c):
            if min(r,c) < 0 or r >= ROWS or c >= COLS or (r,c) in seen or grid[r][c] == '0':
                return
            
            seen.add((r,c))

            dfs(r + 1, c)
            dfs(r, c + 1)
            dfs(r - 1, c)
            dfs(r, c - 1)

        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == '0' or (r,c) in seen: 
                    continue

                dfs(r,c)
                count += 1
        
        return count

