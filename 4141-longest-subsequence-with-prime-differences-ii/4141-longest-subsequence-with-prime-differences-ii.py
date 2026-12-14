class Solution(object):

    
    
    def longestGoodSubsequence(self, nums):
        
        max_ele = max(nums)
        is_prime = [True] * max(2,(max_ele+1))
        is_prime[0]=is_prime[1] = False
        for i in range(2,int(max_ele**0.5)+1):
            if is_prime[i]:
                is_prime[i*i:max_ele+1:i] = [False] * ((max_ele-i*i)//i+1)
        longest = [1]
        n = len(nums)
        dp = [1]*n

        if n==0:
            return 0
        for i in range(n):
            for j in range(i):
                if is_prime[abs(nums[i]-nums[j])]:
                    if dp[j]+1>dp[i]:
                        dp[i] = dp[j]+1
        return max(dp)
