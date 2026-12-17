class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        def vowel(s1:str):
            cnt=0
            for ch in s1:
                if ch in set('aeiouAEIOU'):
                    cnt+=1
            return cnt
        mid=len(s)//2
        a=vowel(s[0:mid])
        b=vowel(s[mid:])
        return a==b