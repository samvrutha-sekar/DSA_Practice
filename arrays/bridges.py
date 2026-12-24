class Solution:
    def criticalConnections(self, V, E):
        adj = [[] for _ in range(V)]

        for u, v in E:
            adj[u].append(v)
            adj[v].append(u)

        vis = [0] * V
        tin = [0] * V
        low = [0] * V
        timer = 0
        bridges = []

        def dfs(node, parent):
            nonlocal timer

            vis[node] = 1
            tin[node] = low[node] = timer
            timer += 1

            for nei in adj[node]:
                if nei == parent:
                    continue

                if not vis[nei]:
                    dfs(nei, node)
                    low[node] = min(low[node], low[nei])

                    if low[nei] > tin[node]:
                        bridges.append([node, nei])

                else:
                    low[node] = min(low[node], tin[nei])

        for i in range(V):
            if not vis[i]:
                dfs(i, -1)

        return bridges