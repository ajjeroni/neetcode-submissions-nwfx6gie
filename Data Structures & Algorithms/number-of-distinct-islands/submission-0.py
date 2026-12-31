class Solution:
    def numDistinctIslands(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        islands = set()

        def dfs(r,c,path):
            if min(r,c) < 0 or r >= ROWS or c >= COLS or grid[r][c] == 0 or (r,c) in visited:
                return False
            
            visited.add((r,c))
            
            if dfs(r + 1, c, path): 
                path.append('R')
            else:
                path.append('O')
            if dfs(r, c + 1, path): 
                path.append('U')
            else:
                path.append('O')
            if dfs(r - 1, c, path): 
                path.append('L')
            else:
                path.append('O')
            if dfs(r, c - 1, path): 
                path.append('D')
            else:
                path.append('O')
            
            return True

 
        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) in visited or grid[r][c] == 0:
                    continue
                
                string = ['X']
                dfs(r,c,string)
                islands.add(''.join(string))
        return len(islands)
        

        # if same it will have the same dfs path
        # (0,0)