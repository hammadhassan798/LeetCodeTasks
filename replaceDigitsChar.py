class Solution(object):
    def replaceDigits(self, s):
        
        chars = list(s)
        for idx in range(1, len(chars), 2):
            basechar = chars[idx - 1]
            shiftval = int(chars[idx])
            chars[idx] = chr(ord(basechar) + shiftval)
        return "".join(chars)
p=Solution()
print(p.replaceDigits("a1c1e1"))