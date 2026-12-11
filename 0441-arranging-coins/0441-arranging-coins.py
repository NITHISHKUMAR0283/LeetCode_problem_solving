class Solution(object):

    def arrangeCoins(self, n):
        
        low = 1
        high = n
        if n==1:
            return n
        
        def possible (curr):
            if ((curr*(curr+1))//2)<=n:
                return True
            
            return False

        while low<high:
            mid = (low+high)//2

            if possible(mid):
                low = mid+1
            else:
                high = mid
        return high-1
        