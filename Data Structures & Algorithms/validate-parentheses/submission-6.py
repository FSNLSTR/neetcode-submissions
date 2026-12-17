class Solution:
    def isValid(self, s: str) -> bool:
        oc = {")":"(", "}":"{", "]":"["}
        closers = oc.keys
        stack = []
        for i in s:
            if i in oc.values():
                stack.append(i)
            elif i in oc:
                if len(stack) >=1:
                    if oc[i] != stack.pop():
                        return False
                else:
                    return False

        if stack != []:
            return False
        else:
            return True


            

    