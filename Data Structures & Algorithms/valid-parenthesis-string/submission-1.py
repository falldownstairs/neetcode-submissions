class Solution:
    def checkValidString(self, s: str) -> bool:
        parenthesisStack = []
        starStack = []
        for i, char in enumerate(s):
            if char == '(':
                parenthesisStack.append(i)
            elif char == '*':
                starStack.append(i)
            else:
                if parenthesisStack:
                    parenthesisStack.pop()
                elif starStack:
                    starStack.pop()
                else:
                    return False
        if len(parenthesisStack) > len(starStack):
            return False
        while parenthesisStack:
            parenthesisIndex = parenthesisStack.pop()
            starIndex = starStack.pop()
            if parenthesisIndex > starIndex:
                return False
        return True