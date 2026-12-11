class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        # time: O(nlogn)
        # space: O(n)
        heap = [-x for x in stones]
        heapq.heapify(heap)

        while len(heap) > 1:
            x = - heapq.heappop(heap)
            y = - heapq.heappop(heap)
            heapq.heappush(heap, - (x - y))
        
        return -heap[0]