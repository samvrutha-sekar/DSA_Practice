
from collections import deque

class Solution:
    def isCycle(self, V: int, adj: list[list[int]]) -> bool:

        visited = [False] * V

        for i in range(V):
            if not visited[i]:
                q = deque()
                q.append((i, -1))
                visited[i] = True

                while q:
                    node, parent = q.popleft()

                    for neighbour in adj[node]:
                        if not visited[neighbour]:
                            visited[neighbour] = True
                            q.append((neighbour, node))

                        elif neighbour != parent:
                            return True

        return False
