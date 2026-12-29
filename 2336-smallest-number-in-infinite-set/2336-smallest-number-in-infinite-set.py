class SmallestInfiniteSet(object):

    def __init__(self):
        
        self.smallest = 1
        self.cache = [True for _ in range(1001)]
    def popSmallest(self):
        """
        :rtype: int
        """
        curr = self.smallest
        while self.smallest<1000:
            if self.cache[self.smallest+1]==True:
                break
            self.smallest+=1
        self.smallest+=1
        self.cache[curr]=False
        return curr
        

    def addBack(self, num):

        if num>=self.smallest:
            self.cache[num]=True
            return
        
        self.smallest = num
        self.cache[self.smallest]=True

        


# Your SmallestInfiniteSet object will be instantiated and called as such:
# obj = SmallestInfiniteSet()
# param_1 = obj.popSmallest()
# obj.addBack(num)