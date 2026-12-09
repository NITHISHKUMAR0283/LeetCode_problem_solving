class Solution(object):
    def numSquares(self, n):
        """
        :type n: int
        :rtype: int
        """
        def explore(remaining,memo):
            if remaining==0:
                return 0
            if remaining in memo:
                return memo[remaining]

            mini_perfect_square = remaining

            i = 1 

            while i*i<=remaining:
                current_perfect_square = i*i    
                left_out = remaining-current_perfect_square

                mini_perfect_square = min(mini_perfect_square, 1+ explore(left_out,memo))

                i+=1
            memo[remaining] = mini_perfect_square
            return mini_perfect_square

        return explore(n,{})