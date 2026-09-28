class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        original_color = image[sr][sc]
        if image[sr][sc] == color:
            return image
        rows = len(image)
        cols = len(image[0])

        direction = [(1,0),(-1,0),(0,1),(0,-1)]
        def dfs(r,c):
            if (r<0 or r >= rows or c<0 or c >= cols or image[r][c] != original_color):
                return
            image[r][c] = color
            for dr, dc in direction:
                dfs(r+dr, c+dc)
        dfs(sr,sc)
        return image

        