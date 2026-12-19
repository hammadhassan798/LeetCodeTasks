class Solution(object):
    def isPrefixString(self, s, words):
        cur=""
        for i in words:
            cur+=i
            if cur == s :
                return True
        if cur != s :
            return False
p=Solution()
print(p.isPrefixString("iloveleetcode",["apples","i","love","leetcode"]))
            
            