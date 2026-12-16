class Solution(object):
    def longestSubarray(self, nums):
        
        n = len(nums)
        if n <= 2:
            return n

        leftlen = [1] * n
        print(leftlen)
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                leftlen[i] = leftlen[i - 1] + 1

        rightlen = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                rightlen[i] = rightlen[i + 1] + 1

        ans = 1
        for i in range(n):
            if leftlen[i] > ans:
                ans = leftlen[i]
            if rightlen[i] > ans:
                ans = rightlen[i]

        for i in range(n):
            if i > 0:
                c1 = leftlen[i - 1] + 1
                if c1 > ans:
                    ans = c1
            if i + 1 < n:
                c2 = 1 + rightlen[i + 1]
                if c2 > ans:
                    ans = c2
            if i > 0 and i + 1 < n and nums[i - 1] <= nums[i + 1]:
                c3 = leftlen[i - 1] + 1 + rightlen[i + 1]
                if c3 > ans:
                    ans = c3

        return ans
p=Solution()
print(p.longestSubarray([2,2,2,2,2]))