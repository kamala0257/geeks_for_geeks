
class Solution:
    def findCheapestCost(self, V, edges, src, dst, k):
        INF = float('inf')
        dist = [INF] * V
        dist[src] = 0

        for _ in range(k + 1):
            temp = dist[:]

            for u, v, w in edges:
                if dist[u] != INF:
                    temp[v] = min(temp[v], dist[u] + w)

            dist = temp

        return dist[dst] if dist[dst] != INF else -1
