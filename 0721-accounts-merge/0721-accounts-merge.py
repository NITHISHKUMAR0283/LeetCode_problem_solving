class Solution(object):
    def accountsMerge(self, accounts):
        parent=defaultdict()
        email_name=defaultdict()
        rank = defaultdict()
        for account in accounts:
            name = account[0]
            first_email=account[1]
            for email in account[1:]:
                parent[email]=email
                email_name[email]=name
                rank[email]=1
        def find(email):
            if email!=parent[email]:
                parent[email]=find(parent[email])
            return parent[email]
        def union(first_email,email):
            root_first = find(first_email)
            root_email = find(email)
            rank_first = rank[root_first]
            rank_email = rank[root_email]
            if root_first==root_email:
                return
            if rank_first == rank_email:
                parent[root_first]=root_email
                rank[root_email]+=1
            elif rank_first<rank_email:
                parent[root_first]=root_email
            else:
                parent[root_email]=root_first
                
            
        for account in accounts:
            first_email=account[1]
            for email in account[2:]:
                union(first_email,email)
        
        group_parent = defaultdict(list)
        for email in parent:
            group_parent[find(email)].append(email)
        result =[]
        for parent in group_parent:
            group_parent[parent].sort()
            result.append([email_name[parent]]+group_parent[parent])
        return result
        