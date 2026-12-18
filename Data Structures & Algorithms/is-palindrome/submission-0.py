class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        str_length = len(s)
        l, r = 0, str_length-1

        while l < r:
            if not s[l].isalnum():
                l += 1
            elif not s[r].isalnum():
                r -= 1
            elif s[l]!=s[r]:
                return False
            else:
                l += 1
                r -= 1

        return True