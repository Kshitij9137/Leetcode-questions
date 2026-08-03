class Solution:
    def updateMatrix(self, mat: List[List[int]]) -> List[List[int]]:
        directions = ([1,0],[-1,0],[0,1],[0,-1])
        r = len(mat)
        c = len(mat[0])
        queue = deque()
        for i in range(r):
            for j in range(c):
                if mat[i][j] == 0:
                    queue.append((i, j))
                else:
                    mat[i][j] = -1

        while queue:
            x, y = queue.popleft()
            for dr, dc in directions:

                nx = x + dr
                ny = y + dc

                if (
                    0 <= nx < r
                    and 0 <= ny < c
                    and mat[nx][ny] == -1
                ):

                    mat[nx][ny] = mat[x][y] + 1

                    queue.append((nx, ny))

        return mat