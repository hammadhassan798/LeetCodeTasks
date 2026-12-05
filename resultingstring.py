class Solution(object):
    def resultingString(self, s):
       
        stk = []
        n = len(s)

        for i in range(n):
            ch = s[i]
            if len(stk) > 0:
                top = stk[-1]
                diff = abs(ord(ch) - ord(top))
                if diff == 1 or diff == 25:
                    stk.pop()
                else:
                    stk.append(ch)
            else:
                stk.append(ch)

        ans = ""
        for item in stk:
            ans += item
        return ans
p=Solution()
print(p.resultingString("abx"))