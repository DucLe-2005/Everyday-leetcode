
import heapq


class Solution:
    def networkDelayTime(self, times: list[list[int]],
                         n: int, k: int) -> int:
        adj = [[] for _ in range(n + 1)]

        for u, v, w in times:
            adj[u].append((v, w))

        for neighbors in adj:
            neighbors.sort()

        dist = [float("inf")] * (n + 1)
        settled = [False] * (n + 1)

        dist[k] = 0
        pq = [(0, k)]

        while pq:
            du, u = heapq.heappop(pq)

            if settled[u]:
                continue

            settled[u] = True

            for v, w in adj[u]:
                if settled[v]:
                    continue

                candidate = du + w

                if candidate < dist[v]:
                    dist[v] = candidate
                    heapq.heappush(pq, (candidate, v))

        result = max(dist[1:])

        if result == float("inf"):
            return -1

        return result
