class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        cnt=[0]*26
        for i in s:
            cnt[ord(i)-ord("a")]+=1
        for j in t:
            cnt[ord(j)-ord("a")]-=1
        for p in cnt:
            if p!=0:
                return False
        return True