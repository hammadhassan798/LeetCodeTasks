class Solution(object):
    def matchReplacement(self, s, sub, mappings):
      
        n = len(s)
        m = len(sub)
        if m > n:
            return False

        allowed = []
        for i in range(128):
            row = [False] * 128
            row[i] = True
            allowed.append(row)

        for pair in mappings:
            oldidx = ord(pair[0])
            newidx = ord(pair[1])
            allowed[oldidx][newidx] = True
            print("allow list in loop is : ",allowed)

        subcodes = []
        for ch in sub:
            subcodes.append(ord(ch))

        scodes = []
        for ch in s:
            scodes.append(ord(ch))

        firstsub = subcodes[0]
        laststart = n - m

        for start in range(laststart + 1):
            if not allowed[firstsub][scodes[start]]:
                print("continue condition is : ",allowed[firstsub][scodes[start]])
                continue

            matched = True
            for j in range(1, m):
                if not allowed[subcodes[j]][scodes[start + j]]:
                    matched = False
                    break

            if matched:
                return True

        return False
p=Solution()
print(p.matchReplacement("fool3e7bar","leet",[["e","3"],["t","7"],["t","8"]]
))