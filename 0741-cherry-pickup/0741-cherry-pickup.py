class Solution(object):
    def cherryPickup(self, grid):


        def explore(r1,c1,r2,dp):
            c2 = r1+c1-r2
            n = len(grid)
            state = (r1,c1,r2)
            if state in dp:
                return dp[state]
            if r1 >= n or r2>=n or c1>=n or c2>=n or grid[r1][c1]==-1 or grid[r2][c2]==-1:
                return float("-inf")
            
            if r1==n-1 and c1 ==n-1 :
                return grid[r1][c1]

            cherry = grid[r1][c1]

            if r1!=r2 or c1!=c2:
                cherry+=grid[r2][c2]

            best_result = max(
                        explore(r1+1,c1,r2+1,dp),
                        explore(r1,c1+1,r2,dp),
                        explore(r1+1,c1,r2,dp),
                        explore(r1,c1+1,r2+1,dp)

            )
            dp[state] = best_result+cherry
            return dp[state]
        dp = {}
        ans = explore(0,0,0,dp)

        return max(0,ans)
            