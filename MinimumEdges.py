
from collections import deque

class Solution:
    def minEdges(self, adj, u, v):
        n = len(adj)
        visited = [False] * n
        q = deque([(u, 0)])
        visited[u] = True

        while q:
            node, dist = q.popleft()

            if node == v:
                return dist

            for nei in adj[node]:
                if not visited[nei]:
                    visited[nei] = True
                    q.append((nei, dist + 1))

        return -1
