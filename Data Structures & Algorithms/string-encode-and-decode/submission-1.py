class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for i in strs:
            lenWord = len(i)
            output += str(lenWord) + "#" + i
        return output


    def decode(self, s: str) -> List[str]:
        output = []
        start = 0

        while start < len(s):
            seperator = s.find('#', start)
            length = int(s[start:seperator])

            word_start = seperator+1
            word_end = word_start + length
            output.append(s[word_start:word_end])
            start = word_end
            
        return output


