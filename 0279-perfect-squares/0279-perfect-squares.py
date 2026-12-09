class Solution(object):
    def numSquares(self, n):

        dp = [float("inf")]*(n+1)
        dp[0] = 0

        i = 1

        while i*i<=n:
            square = i*i            
            for j in range(square,n+1):
                if dp[j-square]+1 < dp[j]:
                    dp[j] = 1+dp[j-square]
            i+=1
        return dp[n]

