import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minHeap = []

        for point in points:
            xi, yi = point
            distance = math.sqrt(xi**2 + yi**2)
            element = (-distance, point)
            minHeap.append(element)
        
        heapq.heapify(minHeap)

        while len(minHeap) > k:
            heapq.heappop(minHeap)
        
        final_points = []

        for element in minHeap:
            final_points.append(element[1])

        return final_points        