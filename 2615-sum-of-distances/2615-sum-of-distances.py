class Solution(object):
    def distance(self, nums):
        
        freq = defaultdict(int)
        count = defaultdict(int)
        for i in range(len(nums)):

            freq[nums[i]]+=i
            count[nums[i]]+=1

        curr =  defaultdict(int)
        ccount = defaultdict(int)
        result = [0 for _ in range(len(nums))]

        for i , ele  in enumerate(nums):
            
            prev = curr[ele]
            pcount = ccount[ele]

            future = freq[ele]-prev-i
            fcount = count[ele]

            futurecount = fcount-1-pcount 

            result[i]= abs(prev-(i*pcount)) + abs((future - (i*futurecount)))

            ccount[nums[i]]+=1
            curr[nums[i]]+=i
        return result
            