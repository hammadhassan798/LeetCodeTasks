class Solution(object):
    def validarrangement(self, pairs):
        
        adj = {}
        outdeg = {}
        indeg = {}

        for pair in pairs:
            u = pair[0]
            v = pair[1]

            if u not in adj:
                adj[u] = []
            adj[u].append(v)

            if u not in outdeg:
                outdeg[u] = 0
            outdeg[u] += 1

            if u not in indeg:
                indeg[u] = 0

            if v not in indeg:
                indeg[v] = 0
            indeg[v] += 1

            if v not in outdeg:
                outdeg[v] = 0

        startnode = pairs[0][0]
        for node in outdeg:
            if outdeg[node] - indeg[node] == 1:
                startnode = node
                break

        nodestack = [startnode]
        path = []

        while len(nodestack) > 0:
            cur = nodestack[-1]
            if cur in adj and len(adj[cur]) > 0:
                nxt = adj[cur].pop()
                nodestack.append(nxt)
            else:
                nodestack.pop()
                path.append(cur)

        path.reverse()

        ans = []
        for i in range(len(path) - 1):
            ans.append([path[i], path[i + 1]])

        return ans
p=Solution()
print(p.validarrangement([[5,1],[4,5],[11,9],[9,4]]))