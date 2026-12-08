class Solution(object):
    def minimumAverageDifference(self, nums):
        
        n = len(nums)
        totalsum = 0
        for val in nums:
            totalsum += val

        leftsum = 0
        bestdiff = 10**18
        bestidx = 0

        for i in range(n):
            leftsum += nums[i]
            leftcnt = i + 1
            leftavg = leftsum // leftcnt

            rightsum = totalsum - leftsum
            rightcnt = n - i - 1
            if rightcnt > 0:
                rightavg = rightsum // rightcnt
            else:
                rightavg = 0

            diff = leftavg - rightavg
            if diff < 0:
                diff = -diff

            if diff < bestdiff:
                bestdiff = diff
                bestidx = i

        return bestidx
p=Solution()
print(p.minimumAverageDifference([2,5,3,9,5,3]))