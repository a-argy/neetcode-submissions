class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # left = 0
        # store = set()

        # best = 0
        # for right in range(len(s)):
            
        #     while s[right] in store:
        #         store.remove(s[left])
        #         left += 1
        #     best = max(best, right - left + 1)
        #     store.add(s[right])
        
        # return best
        
        # theres a slightly faster version with a dict to keep track of the last index of each char, and then you can skip left forward rather than iterating

        left = 0
        last = {}

        best = 0
        for right in range(len(s)):
            if s[right] in last and last[s[right]] >= left:
                left = last[s[right]] + 1
            last[s[right]] = right           
            best = max(best, right - left + 1)
        print(last)
        return best

