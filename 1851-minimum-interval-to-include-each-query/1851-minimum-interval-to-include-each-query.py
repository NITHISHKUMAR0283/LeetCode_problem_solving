class Solution(object):
    def minInterval(self, intervals, queries):
             
        intervals.sort()
        copy = sorted(queries)

        heap = []

        i = 0

        result = {} 
        for q in copy:
            while i<len(intervals) and  intervals[i][0]<=q:
                start , end = intervals[i][0],intervals[i][1]
                heapq.heappush(heap,(end - start+1 , start , end ))
                i+=1
            mini = float("inf")
             
            while heap and heap[0][2]<q :
                heapq.heappop(heap)
            if heap :
                mini =  heap[0][0]
            result[q]= mini            
        for i in range(len(queries)):
            queries [i] = result[queries[i]]
            if queries[i] ==float("inf"):
                queries[i] = -1 
        return queries 
            
