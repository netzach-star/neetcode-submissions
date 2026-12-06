class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset=set(nums)
        best=0

        for i in numset:
            cur=i
            if i-1 not in numset:
                cur=i
                while cur+1 in numset:
                    cur+=1
                best=max(best,cur-i+1)

        return best
            

        