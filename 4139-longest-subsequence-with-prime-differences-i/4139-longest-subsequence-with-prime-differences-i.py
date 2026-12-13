class Solution(object):
    def longestGoodSubsequence(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 1:
            return n
        return (n + 1) // 2
        