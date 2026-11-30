class Solution:
    def dailyTemperatures(self, temp: list[int]) -> list[int]:
        res=[0]*len(temp)
        s=[]
        for i,val in enumerate(temp):
            while s and temp[s[-1]]<val:
                idx=s.pop()
                res[idx]=i-idx
            s.append(i)
        return res
