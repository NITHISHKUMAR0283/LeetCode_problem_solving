class Solution(object):
    def largestRectangleArea(self, heights):
        
        n = len(heights)
        stack = deque()
        largest= 0

        i = 0
        while i<n:
            curr = heights[i]

            while stack and heights[stack[-1]]>=curr:
                r_i = stack.pop()
                l_i = stack[-1] if stack else -1
                width = i-l_i-1
                largest = max(largest,width*heights[r_i])
            stack.append(i)
            i+=1
        while stack:
            top = stack.pop()
            left = stack[-1] if stack else -1
            width = n-left-1
            largest = max(largest,heights[top]*width)
        return largest

