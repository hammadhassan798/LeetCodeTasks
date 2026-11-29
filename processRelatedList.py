class Solution(object):
    def friendRequests(self, n, restrictions, requests):
     
        parent = []
        for i in range(n):
            parent.append(i)

        rank = [0] * n
        ans = []

        for req in requests:
            u = req[0]
            v = req[1]

            cur = u
            while parent[cur] != cur:
                parent[cur] = parent[parent[cur]]
                cur = parent[cur]
            ru = cur

            cur = v
            while parent[cur] != cur:
                parent[cur] = parent[parent[cur]]
                cur = parent[cur]
            rv = cur

            if ru == rv:
                ans.append(True)
                continue

            blocked = False
            for pair in restrictions:
                x = pair[0]
                y = pair[1]

                cur = x
                while parent[cur] != cur:
                    parent[cur] = parent[parent[cur]]
                    cur = parent[cur]
                rx = cur

                cur = y
                while parent[cur] != cur:
                    parent[cur] = parent[parent[cur]]
                    cur = parent[cur]
                ry = cur

                if (rx == ru and ry == rv) or (rx == rv and ry == ru):
                    blocked = True
                    break

            if blocked:
                ans.append(False)
            else:
                if rank[ru] < rank[rv]:
                    parent[ru] = rv
                elif rank[rv] < rank[ru]:
                    parent[rv] = ru
                else:
                    parent[rv] = ru
                    rank[ru] += 1
                ans.append(True)

        return ans
p=Solution()
print(p.friendRequests(3,[[0,1]]
,[[0,2],[2,1]]
))