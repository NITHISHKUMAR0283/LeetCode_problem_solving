class Solution(object):
    def extremumRatioSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        seen = 0
        n = len(nums)
        result =0

        for i in range(n):  
            if nums[i]==nums[seen]:
                result +=i-seen+1
            else:
                seen = i
                result+=1
        return result
