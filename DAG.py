
class Solution:
    def findAncestors(self, adj):
        V = len(adj)
        ancestors = [set() for _ in range(V)]

        for i in range(V):
            visited = [False] * V
            stack = [i]
            visited[i] = True

            while stack:
                node = stack.pop()

                for nei in adj[node]:
                    if not visited[nei]:
                        visited[nei] = True
                        ancestors[nei].add(i)
                        stack.append(nei)

        return [sorted(list(x)) for x in ancestors]
