class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxf=0
        l=0
        count=defaultdict(int)
        res=0

        for i in range(len(s)):
            count[s[i]]+=1
            maxf=max(maxf,count[s[i]])

            if i-l+1-maxf>k:
                count[s[l]]-=1
                l+=1
            res=max(res,i-l+1)
        
        return res
        