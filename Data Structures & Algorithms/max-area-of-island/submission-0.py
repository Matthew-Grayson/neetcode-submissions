class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        directions = [[-1, 0], [0, -1], [1, 0], [0, 1]]
        rowLen = len(grid)
        colLen = len(grid[0])
        maxArea = 0

        def bfs(row, col):
            nonlocal maxArea
            area = 1
            deq = deque()
            deq.append((row, col))
            grid[row][col] = 0

            while deq:
                r, c = deq.popleft()
                for x, y in directions:
                    ar, ac =  r + x, c + y
                    if ar < 0 or ar >= rowLen or ac < 0 or ac >= colLen or grid[ar][ac] == 0:
                        continue
                    area += 1
                    deq.append((ar, ac))
                    grid[ar][ac] = 0
            maxArea = max(area, maxArea)
        
        for row in range(rowLen):
            for col in range(colLen):
                if grid[row][col] == 1:
                    bfs(row, col)        
        return maxArea 