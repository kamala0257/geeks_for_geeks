
import heapq

class Solution:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:
        V = len(adj)
        ans = float('inf')

        for u in range(V):
            for v, w in adj[u]:
                if u < v:
                    dist = [float('inf')] * V
                    dist[u] = 0
                    pq = [(0, u)]

                    while pq:
                        d, node = heapq.heappop(pq)

                        if d > dist[node]:
                            continue

                        for nei, wt in adj[node]:
                            if (node == u and nei == v and wt == w):
                                continue
                            if (node == v and nei == u and wt == w):
                                continue

                            nd = d + wt

                            if nd < dist[nei]:
                                dist[nei] = nd
                                heapq.heappush(pq, (nd, nei))

                    ans = min(ans, dist[v] + w)

        return ans
