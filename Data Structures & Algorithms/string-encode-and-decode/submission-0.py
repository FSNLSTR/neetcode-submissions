class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for i in strs:
            lenWord = len(i)
            output += str(lenWord) + "#" + i
        return output


    def decode(self, s: str) -> List[str]:
        output = []
        for i in range(0, len(s)):
            if s[i] == "#":
                lenWord = int(s[i-1])
                word = s[i+1: i+lenWord+1]
                output.append(word)
        return output
                


