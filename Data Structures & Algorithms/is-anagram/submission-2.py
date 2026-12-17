class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        mySet = {}
        for letter in s:
            if letter in mySet:
                mySet[letter] += 1
            else:
                mySet[letter] = 1

        for letter in t:
            if letter in mySet:
                if mySet[letter] >= 1:
                    mySet[letter] -= 1
                else:
                    return False
            else:
                return False
        
        if all(x == 0 for x in mySet.values()):
            return True
        else:
            return False
