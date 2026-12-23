class Solution:
    def kosaraju(self, V, adj):
        visited = [False] * V
        stack = []

        def dfs(node):
            visited[node] = True

            for nei in adj[node]:
                if not visited[nei]:
                    dfs(nei)

            stack.append(node)

        for i in range(V):
            if not visited[i]:
                dfs(i)

        rev = [[] for _ in range(V)]

        for i in range(V):
            for nei in adj[i]:
                rev[nei].append(i)

        visited = [False] * V

        def dfs2(node):
            visited[node] = True

            for nei in rev[node]:
                if not visited[nei]:
                    dfs2(nei)

        count = 0

        while stack:
            node = stack.pop()

            if not visited[node]:
                dfs2(node)
                count += 1

        return count