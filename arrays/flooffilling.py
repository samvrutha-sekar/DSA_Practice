
class Solution:
    def floodFill(self, image, sr, sc, newColor):
        m = len(image)
        n = len(image[0])

        oldColor = image[sr][sc]

        if oldColor == newColor:
            return image

        def dfs(r, c):
            if r < 0 or r >= m or c < 0 or c >= n:
                return

            if image[r][c] != oldColor:
                return

            image[r][c] = newColor

            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        dfs(sr, sc)

        return image
