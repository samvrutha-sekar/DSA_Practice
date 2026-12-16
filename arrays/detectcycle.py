class Solution:
    def isCyclic(self, V, adj):
        vis = [0] * V
        pathVis = [0] * V

        def dfs(node):
            vis[node] = 1
            pathVis[node] = 1

            for adjNode in adj[node]:
                if not vis[adjNode]:
                    if dfs(adjNode):
                        return True
                elif pathVis[adjNode]:
                    return True

            pathVis[node] = 0
            return False

        for i in range(V):
            if not vis[i]:
                if dfs(i):
                    return True

        return False