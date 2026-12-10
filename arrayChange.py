class Solution(object):
    def arraychange(self, nums, operations):
        posmap = {}
        for idx in range(len(nums)):
            posmap[nums[idx]] = idx
            print("Posmap values in loop : ",posmap)
        for op in operations:
            oldval = op[0]
            newval = op[1]
            idx = posmap[oldval]
            print("Posmap gives with oldval is : ",idx)
            nums[idx] = newval
            del posmap[oldval]
            posmap[newval] = idx

        return nums


p = Solution()
print(p.arraychange([1, 2, 4, 6], [[1, 3], [4, 7], [6, 1]]))