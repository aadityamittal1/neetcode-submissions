from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        heap = [(freq, num) for num, freq in counts.items()]
        heapq.heapify_max(heap)

        return [heapq.heappop_max(heap)[1] for _ in range(k)]
