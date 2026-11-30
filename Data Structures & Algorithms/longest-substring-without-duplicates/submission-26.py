class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hmap = {}
        longestSubstring = 0

        left = 0

        for right in range(len(s)):
            hmap[s[right]] = hmap.get(s[right], 0) + 1
            while hmap[s[right]] != 1:
                hmap[s[left]] -= 1
                if hmap[s[left]] == 0:
                    del hmap[s[left]]

                left += 1        
            
            longestSubstring = max(longestSubstring, right+1-left)
        
        return longestSubstring