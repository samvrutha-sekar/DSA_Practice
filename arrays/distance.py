from collections import deque

class Solution:
    def nearest(self, grid):
        n = len(grid)
        m = len(grid[0])

        q = deque()
        ans = [[0] * m for _ in range(n)]

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    q.append((i, j))
                    ans[i][j] = 0
                else:
                    ans[i][j] = -1

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        while q:
            r, c = q.popleft()

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < n and 0 <= nc < m and ans[nr][nc] == -1:
                    ans[nr][nc] = ans[r][c] + 1
                    q.append((nr, nc))

        return ans