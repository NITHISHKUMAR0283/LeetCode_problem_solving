class Solution(object):
    def mostProfitablePath(self, edges, bob, amount):

        adj = {}
        n = len(edges)+1

        for u,v in edges:
            if u not in adj:
                adj[u]=[]
            if v not in adj:
                adj[v]=[]
            adj[u].append(v)
            adj[v].append(u)

        parent = [-1 for _ in range(n)]
        leaf = set([x for x in range(n)])

        visited = set([0])
        def dfs(curr):
            if curr not in adj:
                return 

            for nei in adj[curr]:

                if nei == curr:
                    continue
                if nei in visited:
                    continue
                visited.add(nei)
                parent[nei] = curr
                if curr in leaf:
                    leaf.remove(curr)
                dfs(nei)
        
        dfs(0)

        cost = [float("-inf")]
        
        path = {}
        t = 0
        b = bob
        while b!=-1:
            path[b]=t
            b = parent [b]
            t+=1
        
        visited  = set([0])
        def dfs(curr,c,t):
            if curr not in adj:
                return
            if curr in path:
                if path[curr]==t:
                    c+=amount[curr]/2
                elif path[curr] >t:
                    c+=amount[curr]
            else:
                c+=amount[curr]
            
            if curr in leaf:
                cost[0] = max(cost[0] ,c )
            for nei in adj[curr]:
                if nei in visited:
                    continue
                visited.add(nei)
                dfs(nei,c,t+1)
        dfs(0,0,0)

        return cost[0]