class Solution:
    def smallestString(self, s: str) -> str:
        s=list(s)
        i=0
        while i<len(s) and s[i]=='a':
            i+=1
        if i==len(s):
            s[-1]='z'
        for j in range(i,len(s)):
            if s[j]=='a':
                return ''.join(s)
            else:
                s[j]=chr(ord(s[j])-1)
        return "".join(s)