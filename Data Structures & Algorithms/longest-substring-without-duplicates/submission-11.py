class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s: return 0
        currString = ""
        currSet = set()
        longest = 1
        for char in s:
            while char in currSet:
                currSet.remove(currString[0])
                currString = currString[1:]
            currSet.add(char)
            currString+=char
            longest = max(longest, len(currString))
        return longest