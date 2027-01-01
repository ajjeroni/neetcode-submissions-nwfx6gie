from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # are there multiple rotting fruits?

        ROWS, COLS = len(grid), len(grid[0])

        
        dq = deque()
        v = set()
        fresh = time = 0
        
    
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    dq.append((r,c,0))
                    v.add((r,c))

        directions = [[1,0], [-1,0], [0,1], [0,-1]]
        def bfs(r,c,count):
            nonlocal fresh

            for d in directions:
                nr,nc = r + d[0], c + d[1]
                if min(nr,nc) < 0 or nr >= ROWS or nc >= COLS or (nr,nc) in v or grid[nr][nc] == 0:
                    continue
                fresh -= 1
                dq.append((nr,nc, count + 1))
                v.add((nr,nc))

        while dq and fresh > 0:
            for _ in range(len(dq)):
                r,c,count = dq.popleft()
                bfs(r,c,count)
            time += 1
        
        return time if fresh == 0 else -1

            
        
        