class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        s=[]
        for i in tokens:
            if i=="+":
                s.append(s.pop()+s.pop())
            elif i=='-':
                sec=s.pop()
                first=s.pop()
                s.append(first-sec)
            elif i=='*':
                s.append(s.pop()*s.pop())
            elif i=='/':
                sec=s.pop()
                first=s.pop()
                s.append(int(first/sec))
            else:
                s.append(int(i))
        return s[0]
