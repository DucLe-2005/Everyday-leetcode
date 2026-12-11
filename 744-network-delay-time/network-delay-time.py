class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        # time: O(V + ElogE)
        # space: O(V + E)
        graph = [[] for _ in range(n + 1)]
        for u, v, w in times:
            graph[u].append([v, w])
        
        dist = [float("inf")] * (n + 1)
        dist[k] = 0
        heap = [(0, k)]

        while heap:
            curr_dist, node = heapq.heappop(heap)

            if curr_dist > dist[node]:
                continue
            
            for nei, distance in graph[node]:
                new_distance = curr_dist + distance

                if new_distance < dist[nei]:
                    dist[nei] = new_distance
                    heapq.heappush(heap, (new_distance, nei))
        
        return max(dist[1:]) if float("inf") not in dist[1:] else -1