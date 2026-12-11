class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        if grid[0][0] == 1 or grid[-1][-1] == 1:
            return -1

        length = 0
        queue = deque([[0, 0]])
        visited = set()
        m, n = len(grid), len(grid[0])

        while queue:
            for _ in range(len(queue)):
                x, y = queue.popleft()
                if x == m - 1 and y == n - 1:
                    return length + 1


                for dx, dy in [[0, 1], [0, -1], [1, 0], [-1, 0], [1, 1], [-1, 1], [1, -1], [-1, -1]]:
                    nx, ny = x + dx, y + dy
                    if (
                        0 <= nx < m and
                        0 <= ny < n and
                        grid[nx][ny] == 0 and
                        (nx, ny) not in visited
                    ):
                        visited.add((nx, ny))
                        queue.append([nx, ny])
                
            length += 1
        
        return -1
        

