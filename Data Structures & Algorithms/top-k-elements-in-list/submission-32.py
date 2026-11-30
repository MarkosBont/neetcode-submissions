class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hmap = {}

        for num in nums:
            hmap[num] = hmap.get(num, 0) + 1

        buckets = [[] for _ in range(len(nums) + 1)] 

        for key, value in hmap.items():
            buckets[value].append(key)
        

        final = []
        index = len(buckets)-1

        while len(final) < k:
            for element in buckets[index]:
                if len(final) == k:
                    return final
                final.append(element)
            index -= 1

        
        return final



        