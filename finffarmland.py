class Solution(object):
    def findFarmland(self, land):
       
        m = len(land)
        n = len(land[0])
        ans = []

        for r in range(m):
            for c in range(n):
                if land[r][c] == 1:
                    r1 = r
                    c1 = c

                    c2 = c1
                    while c2 + 1 < n and land[r1][c2 + 1] == 1:
                        c2 += 1

                    r2 = r1
                    while r2 + 1 < m and land[r2 + 1][c1] == 1:
                        r2 += 1

                    for rr in range(r1, r2 + 1):
                        for cc in range(c1, c2 + 1):
                            land[rr][cc] = 0

                    ans.append([r1, c1, r2, c2])

        return ans
p=Solution()
print(p.findFarmland([[1,0,0],[0,1,1],[0,1,1]]
))