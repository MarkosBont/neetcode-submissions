class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])

        maxArea = 0

        def dfs(row, col):
            if row < 0 or row > ROWS-1 or col < 0 or col > COLS-1 or grid[row][col] == 0:
                return 0 
            
            grid[row][col] = 0

            return 1 + dfs(row-1, col) + dfs(row+1, col) + dfs(row, col-1) + dfs(row, col+1)


        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 1:
                    this_area = dfs(row, col)
                    maxArea = max(maxArea, this_area)
        
        return maxArea


        