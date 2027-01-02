class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        left = 0 
        right = len(needle)
        for i in range(len(haystack)):
            word = haystack[left:right]
            if word == needle:
                return left
            left += 1
            right += 1
        return -1