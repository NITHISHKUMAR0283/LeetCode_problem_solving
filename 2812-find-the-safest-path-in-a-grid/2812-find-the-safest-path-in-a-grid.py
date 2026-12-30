class Solution(object):
    def maximumSafenessFactor(self, grid):

        n = len(grid)
        if grid[0][0]==1 or grid[n-1][n-1]==1:
            return 0
        minheap = []

        
        visited = set()
        for i in range(n):
            for j in range(n):
                if grid[i][j] ==1:
                    visited.add((i,j))
                    heapq.heappush(minheap,(0,i,j))
                    grid[i][j]=0

        directions = {(0,1), (0,-1) , (-1,0) , (1,-0)}

        while minheap:
            dist , i,j = heapq.heappop(minheap)

            for mi,mj in directions:
                ni , nj  = i+mi , j+mj
                if (ni,nj) in visited:
                        continue
                if 0<=ni<n and 0<=nj<n:
                    heapq.heappush(minheap , (dist+1,ni,nj))                    
                    visited.add((ni,nj))
                    grid[ni][nj]=dist+1
        
        heapq.heappush(minheap,(-grid[0][0],0,0))
        visited.clear()
        while minheap:
            score , i,j = heapq.heappop(minheap)
            
            score *=-1
            if i==n-1 and j==n-1:
                return score
            for mi,mj in directions:    
                ni , nj  = i+mi , j+mj
                if (ni,nj) in visited :
                        continue
                if 0<=ni<n and 0<=nj<n:
                    heapq.heappush(minheap , (-min(score, grid[ni][nj]),ni,nj))                    
                    visited.add((ni,nj))
        return 0