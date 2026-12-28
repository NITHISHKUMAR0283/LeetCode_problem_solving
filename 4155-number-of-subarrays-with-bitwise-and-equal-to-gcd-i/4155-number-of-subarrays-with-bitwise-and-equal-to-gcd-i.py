class Solution(object):


    def countSubarrays(self, nums): 

        subarr = []

        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a
        count = len(nums)
        for i in range(0,len(nums)):
            curr = nums[i]
            currarr = []
            currand = curr
            currgcd = curr
            for prevand , prevgcd , freq in subarr:
                currand = prevand & curr
                currgcd = gcd (prevgcd,curr)

                if currarr and currarr[-1][0] == currand and currarr[-1][1] == currgcd:
                    currarr[-1][2]+=freq
                else:
                    currarr.append([currand,currgcd,freq])
                if currand ==currgcd:
                    count+=freq
            subarr = currarr
            if currarr and currarr[-1][0] == curr and currarr[-1][1] == curr:                
                subarr[-1][2]+=1
            else:                
                subarr.append([curr,curr,1])
        
        return count