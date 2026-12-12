class Solution(object):
    def maxProduct(self, nums):
        bound=100000
        n=len(nums)
        arr=[]
        for idx in range(n):
            arr.append([nums[idx], idx])
        arr.sort()
        ans = arr[n - 1][0] * arr[n - 2][0] * arr[n - 3][0]
        cand1 = arr[0][0] * arr[1][0] * arr[n - 1][0]
        if cand1 > ans:
            ans = cand1
        bestpairpos = arr[n - 1][0] * arr[n - 2][0]
        if n >= 4:
            altpair = arr[n - 1][0] * arr[n - 3][0]
            if altpair > bestpairpos:
                bestpairpos = altpair
        bestpairneg = arr[0][0] * arr[1][0]
        if n >= 4:
            altneg = arr[0][0] * arr[2][0]
            if altneg > bestpairneg:
                bestpairneg = altneg

        pairforplus = bestpairpos
        if bestpairneg > pairforplus:
            pairforplus = bestpairneg

        candplus = bound * pairforplus
        if candplus > ans:
            ans = candplus

        if arr[n - 1][1] != arr[0][1]:
            candminus = bound * arr[n - 1][0] * (-arr[0][0])
            if candminus > ans:
                ans = candminus
        if n >= 4:
            c1 = bound * arr[n - 1][0] * (-arr[1][0])
            c2 = bound * arr[n - 2][0] * (-arr[0][0])
            if c1 > ans:
                ans = c1
            if c2 > ans:
                ans = c2

        return ans
        
p=Solution()
print(p.maxProduct([0, 10, 0]))