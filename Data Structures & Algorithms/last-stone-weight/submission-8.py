import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        inverse_stones = [-stone for stone in stones]

        heapq.heapify(inverse_stones)

        while len(inverse_stones) > 1:
            largest = -heapq.heappop(inverse_stones)
            second_largest = -heapq.heappop(inverse_stones)

            if largest > second_largest:
                new_stone = largest - second_largest
                heapq.heappush(inverse_stones, -new_stone)
            
        if len(inverse_stones) == 1:
            return -inverse_stones[0]
        
        else:
            return 0 
