class Solution(object):
    def minimumCost(self, nums, cost, k):
       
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

        totalcost = prefcost[n - 1]
        inf = 10 ** 30
        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            if i == 0:
                prevcost = 0
            else:
                prevcost = prefcost[i - 1]
            best = inf
            for j in range(i, n):
                segcost = prefcost[j] - prevcost
                base = (prefnums[j] + k) * segcost
                toll = k * (totalcost - prefcost[j])
                cur = base + toll + dp[j + 1]
                if cur < best:
                    best = cur
            dp[i] = best

        return dp[0]
p=Solution()
print(p.minCost([3,1,4],[4,6,6],1))