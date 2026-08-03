class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ans = 0
        directions = [
            (1,0),
            (-1,0),
            (0,1),
            (0,-1)
        ]
        r = len(grid)
        c = len(grid[0])
        queue = deque()
        for i in range(r):
            for j in range(c):
                if grid[i][j] == 2:
                    queue.append((i,j))

        while queue:
            for _ in range(len(queue)):
                x,y = queue.popleft()
                
                for dr,dc in directions:
                    nx = x + dr
                    ny = y + dc

                    if (0 <= nx < r and 0 <= ny < c and grid[nx][ny] == 1):
                        grid[nx][ny] = 2
                        queue.append((nx,ny))
            ans += 1

        for i in range(r):
            for j in range(c):
                if grid[i][j] == 1:
                    return -1
                    
        return max(0, ans - 1)