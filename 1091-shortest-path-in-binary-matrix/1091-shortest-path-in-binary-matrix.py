class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        ans = 1
        direction = ([1,0],[-1,0],[0,1],[0,-1],[1,1],[-1,-1],[1,-1],[-1,1])
        r = len(grid)
        c = len(grid[0])
        if grid[0][0] != 0 or grid[r-1][c-1] != 0:
            return -1
        grid[0][0] = 1
        queue = deque([(0,0)])
        while queue:
            for _ in range(len(queue)):
                x,y = queue.popleft()
                if x == r - 1 and y == c - 1:
                    return ans
                for dr,dc in direction:
                    nx = x + dr
                    ny = y + dc
                    if (0 <= nx < r and 0 <= ny < c and grid[nx][ny] == 0):
                        grid[nx][ny] = 1
                        queue.append((nx,ny))
            ans += 1
        return -1

