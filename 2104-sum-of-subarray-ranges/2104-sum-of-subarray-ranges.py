class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans=0
        n=len(nums)
        for i in range(n):
            mini,maxx=math.inf,-math.inf
            for j in range(i,n):
                maxx=max(maxx,nums[j])
                mini=min(mini,nums[j])
                ans+=maxx-mini
        return ans
