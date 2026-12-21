class Solution:
    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        j = i
        while len(s[i:]) > 0:
            while s[j] != '#':
                j += 1
            size = int(s[i:j])
            start= j + 1
            end = start + size
            result.append(s[start:end])
            i = end
            j = i

        return result