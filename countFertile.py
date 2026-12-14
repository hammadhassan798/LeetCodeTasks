class Solution(object):
    def countPyramids(self, grid):
     
        m = len(grid)
        n = len(grid[0])

        leftones = []
        rightones = []
        for i in range(m):
            lrow = [0] * n
            rrow = [0] * n
            for j in range(n):
                if grid[i][j] == 1:
                    if j == 0:
                        lrow[j] = 1
                    else:
                        lrow[j] = lrow[j - 1] + 1
            for j in range(n - 1, -1, -1):
                if grid[i][j] == 1:
                    if j == n - 1:
                        rrow[j] = 1
                    else:
                        rrow[j] = rrow[j + 1] + 1
            leftones.append(lrow)
            rightones.append(rrow)

        total = 0

        for r in range(m):
            for c in range(n):
                if grid[r][c] == 0:
                    continue

                d = 1
                while r + d < m and c - d >= 0 and c + d < n:
                    if leftones[r + d][c] >= d + 1 and rightones[r + d][c] >= d + 1:
                        total += 1
                        d += 1
                    else:
                        break

                d = 1
                while r - d >= 0 and c - d >= 0 and c + d < n:
                    if leftones[r - d][c] >= d + 1 and rightones[r - d][c] >= d + 1:
                        total += 1
                        d += 1
                    else:
                        break

        return total
p=Solution()
print(p.countPyramids([[0,1,1,0],[1,1,1,1]]))