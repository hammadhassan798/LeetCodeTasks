class Solution(object):
    def canMakeSubsequence(self, s, t):
       
        n = len(s)
        m = len(t)
        if n > m:
            return False

        pref = [-1] * n
        pos = 0
        for i in range(n):
            found = -1
            while pos < m:
                if t[pos] == s[i]:
                    found = pos
                    pos += 1
                    break
                pos += 1
            if found == -1:
                break
            pref[i] = found

        if pref[n - 1] != -1:
            return True

        suff = [-1] * n
        pos = m - 1
        for i in range(n - 1, -1, -1):
            found = -1
            while pos >= 0:
                if t[pos] == s[i]:
                    found = pos
                    pos -= 1
                    break
                pos -= 1
            if found == -1:
                break
            suff[i] = found

        for k in range(n):
            if k == 0:
                leftpos = -1
            else:
                leftpos = pref[k - 1]
                if leftpos == -1:
                    continue

            if k == n - 1:
                rightpos = m
            else:
                rightpos = suff[k + 1]
                if rightpos == -1:
                    continue

            if leftpos + 1 < rightpos:
                return True

        return False
p=Solution()
print(p.canMakeSubsequence("cat","chat"))