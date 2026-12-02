class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        
        n = len(s)
        parent = []
        for i in range(n):
            parent.append(i)

        for pair in pairs:
            a = pair[0]
            b = pair[1]

            cur = a
            while parent[cur] != cur:
                parent[cur] = parent[parent[cur]]
                cur = parent[cur]
            ra = cur

            cur = b
            while parent[cur] != cur:
                parent[cur] = parent[parent[cur]]
                cur = parent[cur]
            rb = cur

            if ra != rb:
                parent[rb] = ra

        groups = {}
        for i in range(n):
            cur = i
            while parent[cur] != cur:
                parent[cur] = parent[parent[cur]]
                cur = parent[cur]
            root = cur

            if root not in groups:
                groups[root] = []
            groups[root].append(i)

        res = []
        for _ in range(n):
            res.append("")

        for root in groups:
            idxs = groups[root]
            chars = []
            for idx in idxs:
                chars.append(s[idx])
            chars.sort()

            for k in range(len(idxs)):
                pos = idxs[k]
                res[pos] = chars[k]

        ans = ""
        for ch in res:
            ans += ch
        return ans
p=Solution()
print(p.smallestStringWithSwaps("dcab",[[0,3],[1,2]]))