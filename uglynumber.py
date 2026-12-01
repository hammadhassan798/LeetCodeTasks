class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
       
        x = a
        y = b
        while y != 0:
            temp = x % y
            x = y
            y = temp
        gcdab = x
        lcmab = (a * b) // gcdab

        x = b
        y = c
        while y != 0:
            temp = x % y
            x = y
            y = temp
        bcgcd = x
        lcmbc = (b * c) // bcgcd

        x = a
        y = c
        while y != 0:
            temp = x % y
            x = y
            y = temp
        acgcd = x
        lcmac = (a * c) // acgcd

        x = lcmab
        y = c
        while y != 0:
            temp = x % y
            x = y
            y = temp
        abcgcd = x
        lcmabc = (lcmab * c) // abcgcd

        low = 1
        high = 2000000000
        ans = high

        while low <= high:
            mid = (low + high) // 2
            cnt = (mid // a) + (mid // b) + (mid // c)
            cnt = cnt - (mid // lcmab) - (mid // lcmbc) - (mid // lcmac)
            cnt = cnt + (mid // lcmabc)

            if cnt >= n:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans


p=Solution()

print(p.nthUglyNumber(5,2,11,13))    
            