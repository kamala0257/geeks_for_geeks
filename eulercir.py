
class Solution:
    def isEulerCircuit(self, adj):
        n = len(adj)
        visited = [False] * n

        def dfs(node):
            visited[node] = True
            for nei in adj[node]:
                if not visited[nei]:
                    dfs(nei)

        odd = 0
        start = -1

        for i in range(n):
            if len(adj[i]) > 0:
                start = i

            if len(adj[i]) % 2 != 0:
                odd += 1

        if start == -1:
            return 2

        dfs(start)

        for i in range(n):
            if len(adj[i]) > 0 and not visited[i]:
                return 0

        if odd == 0:
            return 2
        elif odd == 2:
            return 1
        else:
            return 0
