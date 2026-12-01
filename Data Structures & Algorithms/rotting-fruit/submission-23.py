from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        minutes = 0
        numFresh = 0
        
        q = deque()

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 2:
                    q.append((row, col))
                elif grid[row][col] == 1:
                    numFresh += 1

        # all rotten fruits in q
        while q and numFresh > 0:
            for _ in range(len(q)):
                row, col = q.popleft()
                if row-1 >= 0 and grid[row-1][col] == 1:
                        grid[row-1][col] = 2
                        numFresh -=1
                        q.append((row-1,col))

                if row+1 < ROWS and grid[row+1][col] == 1:
                        grid[row+1][col] = 2
                        numFresh -=1
                        q.append((row+1,col))

                if col-1 >= 0 and grid[row][col-1] == 1:
                        grid[row][col-1] = 2
                        numFresh -=1
                        q.append((row,col-1))


                if col+1 < COLS and grid[row][col+1] == 1:
                        grid[row][col+1] = 2
                        numFresh -=1
                        q.append((row,col+1))
            
            minutes += 1
        
        if numFresh > 0:
            return -1
        
        return minutes

