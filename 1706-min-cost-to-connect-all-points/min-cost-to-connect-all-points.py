class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return False
        
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y

        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x

        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1
        
        return True
 
class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        uf = UnionFind(n)
        edges = []

        for u in range(n):
            for v in range(u + 1, n):
                weight = (
                    abs(points[u][0] - points[v][0])
                    + abs(points[u][1] - points[v][1])
                )
                edges.append((u, v, weight))

        edges.sort(key=lambda x: x[2])
        total = 0
        used = 0
        for u, v, w in edges:
            if uf.union(u, v):
                total += w
                used += 1
            
            if used == n - 1:
                break
        
        return total

