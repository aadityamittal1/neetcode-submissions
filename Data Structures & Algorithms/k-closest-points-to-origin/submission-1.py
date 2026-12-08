class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        for x, y in points:
            dist = x**2+y**2
            #max heap so we take off largest if heap size is ever greater than k
            heapq.heappush(distances, (-dist, x, y))
            if len(distances) > k:
                heapq.heappop(distances)
        
        return [[x, y] for d, x, y in distances]
