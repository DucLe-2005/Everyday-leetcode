class DSU:
    def __init__(self, V):
        self.parent = list(range(V + 1))
        self.rank = [0] * (V + 1)
    
    def find(self, x):
        if self.parent[x] == x:
            return x
        
        root = self.find(self.parent[x])
        self.parent[x] = root
        return root
    
    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return
        
        if self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        elif self.rank[root_y] > self.rank[root_x]:
            self.parent[root_x] = root_y
        else:
            self.parent[root_y] = self.parent[root_x]
            self.rank[root_x] += 1

class Solution:
    def minimumCost(self, n: int, connections: list[list[int]]) -> int:
        dsu = DSU(n)
        cost = 0
        count = 0

        for u, v, w in sorted(connections, key=lambda x: x[2]):
            if dsu.find(u) != dsu.find(v):
                dsu.union(u, v)
                cost += w
                count += 1
            
            if count == n - 1:
                break
        
        if count != n - 1:
            return -1
        
        return cost
