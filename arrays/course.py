class Solution:
    def findOrder(self, N, arr):
        adj = [[] for _ in range(N)]
        indegree = [0] * N

        for u, v in arr:
            adj[v].append(u)
            indegree[u] += 1

        q = deque()

        for i in range(N):
            if indegree[i] == 0:
                q.append(i)

        ans = []

        while q:
            node = q.popleft()
            ans.append(node)

            for nei in adj[node]:
                indegree[nei] -= 1

                if indegree[nei] == 0:
                    q.append(nei)

        if len(ans) == N:
            return ans

        return []