class Allocator(object):

    def __init__(self, n):
        self.memory = [-1 for _ in range(n)]
        


    def allocate(self, size, mID):
        """
        :type size: int
        :type mID: int
        :rtype: int
        """
        left = 0 
        n = len(self.memory)
        right = 0
        while right<n:
            if self.memory[right]==-1:
                left = right
                curr = right+1
                while curr<n and self.memory[curr]==-1 and curr-right<size:
                    curr+=1
                if curr-right<size:
                    right = curr
                    continue
                else:
                    self.memory[left:curr] = [mID for _ in range(size)]             
                    return left
            right+=1
        return -1             


        

    def freeMemory(self, mID):
        
        n = len(self.memory)
        right = 0
        count = 0
        while right <n:
            if self.memory[right]==mID:                
                self.memory[right] =-1
                count+=1
            right+=1
        return count

        


# Your Allocator object will be instantiated and called as such:
# obj = Allocator(n)
# param_1 = obj.allocate(size,mID)
# param_2 = obj.freeMemory(mID)