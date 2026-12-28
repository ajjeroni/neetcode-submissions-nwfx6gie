class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        if image[sr][sc] == color:
            return image

        def dfs(grid, r, c, seen, org):
            ROWS, COLS = len(grid), len(grid[0])
            if min(r,c) < 0 or r >= ROWS or c >= COLS or grid[r][c] in seen or grid[r][c] != org:
                return
            
            grid[r][c] = color
            seen.add((r,c))

            dfs(grid, r + 1, c, seen, org)
            dfs(grid, r, c + 1, seen, org)
            dfs(grid, r - 1, c, seen, org)
            dfs(grid, r, c - 1, seen, org)

        dfs(image, sr, sc, set(), image[sr][sc])

        return image
