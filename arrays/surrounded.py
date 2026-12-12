
class Solution:
    def fill(self, mat):
        n = len(mat)
        m = len(mat[0])

        def dfs(i, j):
            if i < 0 or j < 0 or i >= n or j >= m:
                return

            if mat[i][j] != 'O':
                return

            mat[i][j] = '#'

            dfs(i + 1, j)
            dfs(i - 1, j)
            dfs(i, j + 1)
            dfs(i, j - 1)

        for i in range(n):
            if mat[i][0] == 'O':
                dfs(i, 0)
            if mat[i][m - 1] == 'O':
                dfs(i, m - 1)

        for j in range(m):
            if mat[0][j] == 'O':
                dfs(0, j)
            if mat[n - 1][j] == 'O':
                dfs(n - 1, j)

        for i in range(n):
            for j in range(m):
                if mat[i][j] == 'O':
                    mat[i][j] = 'X'
                elif mat[i][j] == '#':
                    mat[i][j] = 'O'

        return mat
