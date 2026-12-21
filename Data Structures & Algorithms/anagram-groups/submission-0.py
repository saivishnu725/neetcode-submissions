class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        table = {}
        for word in strs:
            key = "".join(sorted(word))
            table.setdefault(key, []).append(word)
        return list(table.values())
