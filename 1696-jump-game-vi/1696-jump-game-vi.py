class Solution:
    def maxResult(self, nums: List[int], k: int) -> int:
        n = len(nums)
        q= []
        val = 0
        for i in range(n):
            while q and q[0][1] + k < i:
                heapq.heappop(q)
            maxV = 0
            if q:
                maxV = -q[0][0]
            val = nums[i] + maxV
            heapq.heappush(q, [-val, i])
        return val