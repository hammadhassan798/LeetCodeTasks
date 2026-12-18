class Solution(object):
    def longestArithmetic(self, nums):
      
        n = len(nums)
        if n <= 2:
            return n

        leftlen = [1] * n
        leftlen[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                leftlen[i] = leftlen[i - 1] + 1
            else:
                leftlen[i] = 2

        rightlen = [1] * n
        rightlen[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 2] - nums[i + 1] == nums[i + 1] - nums[i]:
                rightlen[i] = rightlen[i + 1] + 1
                print(rightlen[i])
            else:
                rightlen[i] = 2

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
            if 0 < i and i + 1 < n:
                span = nums[i + 1] - nums[i - 1]
                if span % 2 == 0:
                    step = span // 2
                    if i >= 2 and nums[i - 1] - nums[i - 2] == step:
                        leftpart = leftlen[i - 1]
                    else:
                        leftpart = 1
                    if i + 2 < n and nums[i + 2] - nums[i + 1] == step:
                        rightpart = rightlen[i + 1]
                    else:
                        rightpart = 1
                    c3 = leftpart + 1 + rightpart
                    if c3 > ans:
                        ans = c3

        return ans
p=Solution()
print(p.longestArithmetic([2,2,2]))