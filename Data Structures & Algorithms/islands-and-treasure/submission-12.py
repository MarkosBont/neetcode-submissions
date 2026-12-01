from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS = len(grid)
        COLS = len(grid[0])

        self.q = deque()
        self.seen = set()

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 0:
                    self.q.append((row,col))
                    self.seen.add((row,col))
        
        def addToQ(rows, cols, row, col):
            if row < 0 or row > rows-1 or col < 0 or col > cols-1 or (row,col) in self.seen or grid[row][col] == -1:
                return
            
            self.q.append((row, col))
            self.seen.add((row,col))

            return 

        distance = 0
        while self.q:
            for _ in range(len(self.q)):
                row, col = self.q.popleft()
                grid[row][col] = distance

                addToQ(ROWS, COLS, row-1, col)
                addToQ(ROWS, COLS, row+1, col)
                addToQ(ROWS, COLS, row, col-1)
                addToQ(ROWS, COLS, row, col+1)
            
            distance += 1

