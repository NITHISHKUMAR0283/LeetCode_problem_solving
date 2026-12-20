class Solution(object):
    def trapRainWater(self, heightMap):
        """
        :type heightMap: List[List[int]]
        :rtype: int
        """
        
        heap = []
        m = len(heightMap)
        n = len(heightMap[0])        
        visited = set()

        for i in range(m):
            for j in range(n):
                if i ==0 or j == 0 or i==m-1 or j ==n-1:
                    heapq.heappush(heap,(heightMap[i][j],i,j))
                    visited.add((i,j))
        
        volume = 0
        directions = {(0,1),(0,-1),(-1,0),(1,0)}
        while heap:
            curr_h , si,sj = heapq.heappop(heap)
            for mi,mj in directions:
                i,j  = si+mi , sj+mj
                if 0<=i<m and 0<=j<n and (i,j) not in visited:
                    nei = heightMap[i][j]
                    store = curr_h-nei
                    if store>0:
                        volume+=store
                    next = max(curr_h,nei)                    
                    visited.add((i,j))
                    heapq.heappush(heap,(next,i,j))
        return volume

