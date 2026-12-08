class Solution:
    def minimumOperations(self, nums: list[int]) -> int:
        num=set(nums)
        cnt=0
        for i in num:
            if i!=0:
                cnt+=1
        return cnt