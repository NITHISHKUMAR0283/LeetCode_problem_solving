class Solution(object):
    def digitsum (self,num):
        sum = 0
        while num>0:
            sum+=num%10
            num/=10
        return sum

    def countPairs(self, nums, d):
        
        freq = defaultdict(int)
        count = 0
        i = (d*-1)-1

        n = len(nums)

        for j in range(n):
            i+=1
            
            curr = self.digitsum(nums[j])
            if i>=0:
                digi = self.digitsum(nums[i])
                freq[digi]+=1

            
            count+=freq[curr]
        return count

