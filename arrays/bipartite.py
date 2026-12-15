from collections import deque

class Solution:
    def isBipartite(self, V, edges):

        adj = [[] for _ in range(V)]

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        color = [-1] * V

        for i in range(V):

            if color[i] == -1:

                q = deque([i])
                color[i] = 0

                while q:

                    node = q.popleft()

                    for neighbor in adj[node]:

                        if color[neighbor] == -1:
                            color[neighbor] = 1 - color[node]
                            q.append(neighbor)

                        elif color[neighbor] == color[node]:
                            return False

        return True