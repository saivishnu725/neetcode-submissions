class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        freq = {}

        for c in s:
            freq[c] = freq.get(c, 0) + 1

        for c in t:
            if freq.get(c, 0) != 0:
                freq[c] -= 1
            else:
                return False
        return True
        # not testing again because it is also checked above
        # return all(count == 0 for count in freq.values())
