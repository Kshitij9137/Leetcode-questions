class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:

        m,n = len(image), len(image[0])
        original_color = image[sr][sc]

        if image[sr][sc] == color:
            return image
        
        def dfs(i,j):
            if (not 0 <= i < m) or (not 0 <= j < n) or image[i][j] != original_color:
                return

            image[i][j] = color

            dfs(i+1,j)
            dfs(i-1,j)
            dfs(i,j+1)
            dfs(i,j-1)

        dfs(sr,sc)
        return image