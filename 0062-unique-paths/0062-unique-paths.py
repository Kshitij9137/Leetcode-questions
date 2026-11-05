class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        path = [[0 for _ in range(n)] for _ in range(m)]
        for i in range(0,n):
            path[0][i] = 1
        for j in range(0,m):
            path[j][0] = 1
        for i in range(1,m):
            for j in range(1,n):
                path[i][j] = path[i-1][j] + path[i][j-1]
        return path[m-1][n-1]