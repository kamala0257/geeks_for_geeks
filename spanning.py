
import heapq

class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        V = len(adj)
        visited = [False] * V
        pq = [(0, 0)]
        total = 0

        while pq:
            wt, node = heapq.heappop(pq)

            if visited[node]:
                continue

            visited[node] = True
            total += wt

            for neighbor, weight in adj[node]:
                if not visited[neighbor]:
                    heapq.heappush(pq, (weight, neighbor))

        return total
