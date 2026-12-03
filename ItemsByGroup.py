class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
       
        newgroup = []
        nextgid = m
        for i in range(n):
            if group[i] == -1:
                newgroup.append(nextgid)
                nextgid += 1
            else:
                newgroup.append(group[i])

        totalgroups = nextgid

        itemgraph = []
        for i in range(n):
            itemgraph.append([])
        itemindeg = [0] * n

        groupgraph = []
        for g in range(totalgroups):
            groupgraph.append([])
        groupindeg = [0] * totalgroups

        for cur in range(n):
            gcur = newgroup[cur]
            for prev in beforeItems[cur]:
                itemgraph[prev].append(cur)
                itemindeg[cur] += 1

                gprev = newgroup[prev]
                if gprev != gcur:
                    groupgraph[gprev].append(gcur)
                    groupindeg[gcur] += 1

        itemq = []
        for i in range(n):
            if itemindeg[i] == 0:
                itemq.append(i)

        itemorder = []
        idx = 0
        while idx < len(itemq):
            u = itemq[idx]
            idx += 1
            itemorder.append(u)
            for nxt in itemgraph[u]:
                itemindeg[nxt] -= 1
                if itemindeg[nxt] == 0:
                    itemq.append(nxt)

        if len(itemorder) != n:
            return []

        groupq = []
        for g in range(totalgroups):
            if groupindeg[g] == 0:
                groupq.append(g)

        grouporder = []
        gidx = 0
        while gidx < len(groupq):
            gu = groupq[gidx]
            gidx += 1
            grouporder.append(gu)
            for gnxt in groupgraph[gu]:
                groupindeg[gnxt] -= 1
                if groupindeg[gnxt] == 0:
                    groupq.append(gnxt)

        if len(grouporder) != totalgroups:
            return []

        buckets = []
        for g in range(totalgroups):
            buckets.append([])

        for item in itemorder:
            gid = newgroup[item]
            buckets[gid].append(item)

        ans = []
        for gid in grouporder:
            for item in buckets[gid]:
                ans.append(item)

        return ans
p=Solution()
print(p.sortItems(8,2,[-1,-1,1,0,0,1,0,-1],[[],[6],[5],[6],[3,6],[],[],[]]))