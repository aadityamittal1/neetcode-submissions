class Solution:
    def isValid(self, s: str) -> bool:
        check = []
        if len(s) < 2:
            return False
        for char in s:
            if char in "([{":
                check.append(char)
            else:
                if len(check) == 0:
                    return False
                closing = check.pop()
                if closing == '[' and char != ']':
                    return False
                if closing == '(' and char != ')':
                    return False
                if closing == '{' and char != '}':
                    return False
        if len(check) != 0:
            return False
        return True
        