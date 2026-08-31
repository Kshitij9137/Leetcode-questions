class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:

        m,n = len(image), len(image[0])
        original_color = image[sr][sc]

        if image[sr][sc] == color:
            return image
        
        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        def dfs(i,j):
            
            if (not 0 <= i < m) or (not 0 <= j < n) or image[i][j] != original_color:
                return

            image[i][j] = color

            for dr, dc in directions:
                dfs(i + dr, j + dc)

        dfs(sr,sc)
        return image