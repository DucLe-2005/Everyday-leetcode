class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        fresh = 0
        queue = deque([])
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    fresh += 1
                elif grid[i][j] == 2:
                    queue.append([i, j])
        
        visited = set()
        time = 0
        while queue:
            for _ in range(len(queue)):
                x, y = queue.popleft()

                for dx, dy in [[0, 1], [0, -1], [1, 0], [-1, 0]]:
                    nx, ny = x + dx, y + dy
                    if (
                        0 <= nx < m and
                        0 <= ny < n and
                        grid[nx][ny] == 1 and
                        (nx, ny) not in visited
                    ):
                        visited.add((nx, ny))
                        fresh -= 1
                        queue.append([nx, ny])
            
            if queue:
                time += 1
        
        return time if fresh == 0 else -1
        