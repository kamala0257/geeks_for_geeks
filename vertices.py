from collections import deque

class Solution:
    def countPaths(self, adj, src, dest):
        MOD = 10**9 + 7
        V = len(adj)

        indegree = [0] * V

        for i in range(V):
            for j in adj[i]:
                indegree[j] += 1

        q = deque()

        for i in range(V):
            if indegree[i] == 0:
                q.append(i)

        dp = [0] * V
        dp[src] = 1

        while q:
            node = q.popleft()

            for neighbor in adj[node]:
                dp[neighbor] = (dp[neighbor] + dp[node]) % MOD

                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    q.append(neighbor)

        return dp[dest]
