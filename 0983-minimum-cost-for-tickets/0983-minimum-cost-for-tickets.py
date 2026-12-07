class Solution(object):
    def explore(self,days,cost,valid,i,memo):
        
        if i>=len(days):
            return 0
        
        if valid>=days[i]:
            return self.explore(days,cost,valid,i+1,memo)
        
        state = (i,valid)

        if state in memo:
            return memo[state]

        first = self.explore(days,cost,days[i],i+1,memo)+cost[0]

        seven  = self.explore(days,cost,days[i]+6,i+1,memo)+cost[1]

        thirty = self.explore(days,cost,days[i]+29,i+1,memo)+cost[2]

        memo[state] = min(first,min(seven,thirty))

        return memo[state]

    def mincostTickets(self, days, costs):
        
        return self.explore(days,costs,0,0,{})


        