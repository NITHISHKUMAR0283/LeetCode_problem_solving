class Solution(object):
    def arrayChange(self, nums, operations):
        
        val_ind ={}

        for i in range(len(nums)):
            val_ind[nums[i]] = i
        
        for val,rep in operations:
            ind = val_ind[val]
            del val_ind[val]
            nums[ind] = rep
            val_ind[rep] = ind
        return nums
        