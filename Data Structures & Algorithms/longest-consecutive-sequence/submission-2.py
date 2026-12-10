class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        longest = 0
        currLen = 0
        currNum = ""

        for i in nums:
            if currNum == "":
                currLen = 1
                longest = 1
            elif (i == currNum):
                pass
            elif (i - currNum) == 1:
                currLen +=1
                if currLen > longest:
                    longest = currLen
            else:
                currLen = 1
            currNum = i
        return longest