class Solution(object):
    def minReorder(self, n, connections):
        """
        :type n: int
        :type connections: List[List[int]]
        :rtype: int
        """
        incoming={}
        outgoing = {}
        for u,v in connections:
            if v not in incoming:
                incoming[v] = []
            if u not in outgoing:
                outgoing[u] = []
            outgoing[u].append(v)
            incoming[v].append(u)
        
        visited = set()
        q = deque()
        q.append(0)

        count = 0
        while q:
            for _ in range(len(q)):
                u = q.popleft()
                if u  in incoming:
                    
                    for nei in incoming[u]:
                        if nei in visited:
                            continue
                        q.append(nei)
                if u in outgoing:
                    for nei in outgoing[u]:
                    
                        if nei in visited:
                            continue
                        
                        count+=1
                        q.append(nei)
                visited.add(u)
        return count     

