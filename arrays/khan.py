class Solution:
    def topoSort(self, V, adj):
        indegree = [0] * V

        for i in range(V):
            for node in adj[i]:
                indegree[node] += 1

        q = deque()

        for i in range(V):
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

        return ans
