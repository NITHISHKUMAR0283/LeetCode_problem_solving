class Solution(object):        
    def minOperations(self, nums):
        
        parent  = {}
        n = len(nums)
    
        def par(i):
            if i!=parent[i]:
                parent[i] = par(parent[i])
            return parent[i]

        for i in range(n):
            parent[nums[i]]=nums[i]

        count = 0

        for i in range(n//2):
            j = n-i-1
            i_p = par(nums[i])
            jp = par(nums[j])

            if i_p !=jp:
                parent[i_p] = jp
                
                count+=1
        return count
                
                