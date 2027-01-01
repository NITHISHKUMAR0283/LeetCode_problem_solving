class Solution(object):
    def minOperations(self, nums, x):
        """
        :type nums: List[int]
        :type x: int
        :rtype: int
        """
        n = len(nums)
        l_op = [-1 for _ in range(n+1)]
        r_op = [-1 for _ in range(n+1)]

        lsum = 0
        rsum = 0
        operations = float("inf")
        for i in range(n):
            lsum+=nums[i]
            l_op[i+1] = lsum
            rsum+=nums[n-i-1]
            r_op[i+1] = rsum 
        left  =  bisect.bisect_left(l_op , x)
        if left !=0 and left != len(l_op) and l_op[left]==x:
            operations = left
        right = bisect.bisect_left(r_op , x)
        if right !=0  and right < len(r_op) and r_op[right]==x:
            operations = min (operations , right )
        for i in range(1,n):
            curr = l_op[i]
            complement = x-curr
            r_ind = bisect.bisect_left(r_op , complement)
            if r_ind ==0 or r_ind == len(r_op):
                continue
            if r_op[r_ind]==complement and r_ind+i<n:
                operations = min(operations , r_ind+i)
        return operations if operations!= float("inf") else -1
        