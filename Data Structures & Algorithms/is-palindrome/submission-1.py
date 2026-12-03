class Solution:
    def isPalindrome(self, s: str) -> bool:
        compressed = ""
        for i in s:
            if i.isalnum():
                compressed+=i
        compressed = compressed.lower()
        last = len(compressed) - 1
        for i in range(len(compressed)):
            if i == last or i > last:
                quit
            elif compressed[i] == compressed[last]:
                last-=1
            else:
                return False
        return True