class Solution(object):
    def minimumSubarrayLength(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        bits = [0 for _ in range(30)]

        n = len(nums)
        left = 0
        right = 0
        shortest = float("inf")

        def add (ele,value):
            binary = bin(ele)[2::].zfill(30)
            for b in range(30):
                if binary[b]=="1":
                    if bits[b]==0:
                        value += (1<<(29-b))
                    bits[b]+=1

            return value
        def delete (ele,value):
            
            binary = bin(ele)[2:].zfill(30)    
            for b in range(30):
                if binary[b]=="1":
                    bits[b]-=1
                    if bits[b]==0:
                        value -= (1<<(29-b))
            
            return value

        binor = 0

        for right in range(n):
            binor = add(nums[right],binor)
            if binor>=k:
                shortest = min(shortest , right-left+1)
                
            while left<=right and binor>=k:
                binor = delete(nums[left],binor)
                
                shortest = min(shortest , right - left+1)
                left+=1
            
        return shortest if shortest!=float("inf") else -1
            

