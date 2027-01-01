from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        if grid[0][0] == 1:
            return -1

        ROWS, COLS = len(grid), len(grid[0])
        dq = deque()
        v = set()

        dq.append((0,0,1))
        v.add((0,0))

        direction = [[1,0],[-1,0],[0,-1],[0,1],[1,-1],[1,1],[-1,-1],[-1,1]]
        
        def add_direction(r,c,l):
            for d in direction:
                nr, nc = r + d[0], c + d[1]
                if min(nr, nc) < 0 or nr >= ROWS or nc >= COLS or (nr,nc) in v or grid[nr][nc] == 1:
                    continue
                v.add((nr,nc))
                dq.append((nr,nc,l+1))

        while dq:
            print(dq)

            for _ in range(len(dq)):
                r,c,length = dq.popleft()

                if r == ROWS - 1 and c == COLS - 1:
                    return length

                add_direction(r,c,length)



        return -1
            
    







        