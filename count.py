
class Solution:
    def countSCC(self, adj):
        V = len(adj)
        visited = [False] * V
        stack = []

        for i in range(V):
            if not visited[i]:
                visited[i] = True
                st = [(i, 0)]

                while st:
                    node, idx = st[-1]

                    if idx < len(adj[node]):
                        nei = adj[node][idx]
                        st[-1] = (node, idx + 1)

                        if not visited[nei]:
                            visited[nei] = True
                            st.append((nei, 0))
                    else:
                        stack.append(node)
                        st.pop()

        rev = [[] for _ in range(V)]

        for i in range(V):
            for j in adj[i]:
                rev[j].append(i)

        visited = [False] * V
        count = 0

        while stack:
            node = stack.pop()

            if not visited[node]:
                count += 1
                st = [node]
                visited[node] = True

                while st:
                    curr = st.pop()

                    for nei in rev[curr]:
                        if not visited[nei]:
                            visited[nei] = True
                            st.append(nei)

        return count
