class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grams = {}
        for word in strs:
            key = "".join(sorted(word))
            if key in grams:
                grams[key].append(word)
            else:
                grams[key] = []
                grams[key].append(word)
        
        return list(grams.values())


        