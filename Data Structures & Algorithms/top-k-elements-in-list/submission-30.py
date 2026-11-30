class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hmap = {}

        for num in nums:
            hmap[num] = hmap.get(num, 0) + 1
        
        kv_pairs = []

        for key, value in hmap.items():
            kv_pairs.append((key, value))
        
        kv_pairs.sort(key = lambda x:x[1], reverse=True)

        final = []

        index = 0
        while len(final) < k:
            final.append(kv_pairs[index][0])
            index += 1
        
        return final



        