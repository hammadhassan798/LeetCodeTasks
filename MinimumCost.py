class Solution(object):
    def minCost(self, nums, cost, k):
        
        n = len(nums)

        prefnums = [0] * n
        prefcost = [0] * n
        runn = 0
        runc = 0
        for i in range(n):
            runn += nums[i]
            runc += cost[i]
            prefnums[i] = runn
            prefcost[i] = runc

        inf = 10 ** 30
        dp = [[inf] * (n + 1) for _ in range(n + 1)]
        dp[n] = [0] * (n + 1)

        for idx in range(n - 1, -1, -1):
            if idx == 0:
                prevcost = 0
            else:
                prevcost = prefcost[idx - 1]
            for part in range(n):
                order = part + 1
                best = inf
                for r in range(idx, n):
                    factor1 = prefnums[r] + k * order
                    factor2 = prefcost[r] - prevcost
                    cur = factor1 * factor2 + dp[r + 1][part + 1]
                    if cur < best:
                        best = cur
                dp[idx][part] = best

        return dp[0][0]
p=Solution()
print(p.minCost([3,1,4],[4,6,6],1))