class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        # time: O(V + E)
        # space: O(V + E)
        adj_list = [[] for _ in range(n)]
        for src, dest in edges:
            adj_list[src].append(dest)
            adj_list[dest].append(src)
        
        queue = deque([source])
        visited = set()
        while queue:
            node = queue.popleft()

            if node == destination:
                return True
            
            visited.add(node)
            for nei in adj_list[node]:
                if nei not in visited:
                    queue.append(nei)
        
        return False
