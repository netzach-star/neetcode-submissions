class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        company={ ")" : "(", "]" : "[", "}" : "{" }

        for i in s:
            if i in company:
                if not stack or company[i]!=stack[-1]:
                    return False
                stack.pop()
            else:
                stack.append(i)
        return not stack