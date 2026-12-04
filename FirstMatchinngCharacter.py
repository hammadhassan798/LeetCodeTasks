class Solution(object):
    def firstMatchingIndex(self, s):
        i=0
        j=len(s)-1
        while i <=j :
            if s[i] == s[j]:
                return i
            i +=1
            j-=1
        return -1
p=Solution()
print(p.firstMatchingIndex("abcdab"))