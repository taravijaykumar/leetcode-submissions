class UnionFind:
    def __init__(self, size):
        self.parent = list(range(size))
    
    def find(self, i):
        if self.parent[i] == i:
            return i
        return self.find(self.parent[i])
    
    def union(self, i, j):
        irep = self.find(i)
        jrep = self.find(j)
        
        self.parent[irep] = jrep

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        uf = UnionFind(len(accounts))
        email_to_account = {}

        for i, account in enumerate(accounts):
            emails = account[1:]
            for email in emails:
                if email in email_to_account:
                    uf.union(i, email_to_account[email])
                else:
                    email_to_account[email] = i
        print(email_to_account)

        groups = defaultdict(list)
        for email, idx in email_to_account.items():
            root = uf.find(idx)
            groups[root].append(email)
        print(groups)

        result = []
        for root, emails in groups.items():
            name = accounts[root][0]
            result.append([name] + sorted(emails))

        return result
