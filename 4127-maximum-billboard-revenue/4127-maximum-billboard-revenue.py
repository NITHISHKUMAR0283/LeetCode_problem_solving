class Solution(object):
    def maxRevenue(self, positions, revenue, gap, boost):
        n = len(positions)
        
        pref = [0 for _ in range(n)]

        for i in range(n):
            pos = positions[i]
            frontier =bisect.bisect_right(positions,pos-gap)-1
            pref[i] = max(revenue[i],revenue[i]+pref[frontier] if frontier>=0 else 0)
            pref[i] = max(pref[i],pref[i-1] if i>0 else 0)
        suff = [0 for _ in range(n)]
        
        for j in range(n-1,-1,-1):
            pos = positions[j]
            back = bisect.bisect_left(positions,pos+gap)
            
            suff[j] = max(revenue[j],revenue[j]+suff[back] if back<n else 0)
            suff[j] = max(suff[j],suff[j+1] if j<n-1 else 0) 

        ans = pref[n-1]

        for i in range(n):
            pos = positions[i]
            left = bisect.bisect_right(positions,pos-2*gap)-1
            right =bisect.bisect_left(positions,pos+2*gap)
            l = pref[left] if left>=0 else 0
            right = suff[right] if right<n else 0
            ans = max(ans,l+revenue[i]*boost+right)
        return ans