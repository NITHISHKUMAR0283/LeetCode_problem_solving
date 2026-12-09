class Solution(object):
    def combinationSum(self, candidates, target):

        candidates.sort()
        solution = []

        def explore(remaining,i,curr):
            
            if remaining<0:
                return 
            
            if remaining==0:
                if curr not in solution:
                    solution.append(curr[:])
            
            for j in range(i,len(candidates)):
                curr.append(candidates[j])
                explore(remaining-candidates[j],j, curr)
                curr.pop()
        
        explore(target,0,[])

        return list(solution)