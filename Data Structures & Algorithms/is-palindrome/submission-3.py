class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_s = ""

        for ch in range(len(s)):
            if s[ch].isalnum():
                new_s += s[ch]

        new_s = new_s.lower()
        i = 0
        j = len(new_s) - 1
        while i < j:
            if(new_s[i] == new_s[j]):
                i += 1
                j -= 1
            else:
                return False
        return True