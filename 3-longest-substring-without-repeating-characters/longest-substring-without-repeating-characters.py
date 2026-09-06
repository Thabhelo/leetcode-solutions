class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        l = 0
        max_len = 0

        for r in range(len(s)):
            # if s[r] is already in our window, shrink from the left
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
            
            # window [l...r] is guaranteed valid now
            seen.add(s[r])
            max_len = max(max_len, r - l + 1)
        return max_len