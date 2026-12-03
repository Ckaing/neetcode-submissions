class Solution:
    def isPalindrome(self, s: str) -> bool:
        compressed = ""
        for i in s:
            if i.isalnum():
                compressed+=i
        compressed = compressed.lower()
        print(compressed)
        last = len(compressed) - 1
        for i in range(len(compressed)):
            print(f"i is {i}, {s[i]}")
            print(f"last is {last}, {s[last]}")
            if i == last or i > last:
                quit
            elif compressed[i] == compressed[last]:
                print(compressed[i])
                last-=1
            else:
                return False
        return True