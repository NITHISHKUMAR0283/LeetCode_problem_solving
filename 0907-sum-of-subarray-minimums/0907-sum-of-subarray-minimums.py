class Solution(object):
    def sumSubarrayMins(self, arr):
        n = len(arr)
        MOD = 10**9+7
        stack = deque()
        stack.append((0,-1))
        result = 0

        for i in range(n+1):
            if i==n:
                curr = 0
            else:
                curr = arr[i]
            while stack[-1][0]>curr:
                top_ele , top_ind = stack.pop()
                small_left = stack[-1][1]
                no_sub = (i-top_ind)*(top_ind-small_left)
                result=((result)%MOD+(no_sub*top_ele)%MOD)%MOD
            stack.append((curr,i))
            
        return result
