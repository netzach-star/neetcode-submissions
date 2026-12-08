class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if len(s)<len(t):
            return ""

        l=0
        windows=defaultdict(int)
        countT=defaultdict(int)

        for i in t:
            countT[i]+=1

        have,need=0,len(countT)
        res,resLen=[-1,-1],len(s)+1

        for r in range(len(s)):
            c=s[r]
            windows[c]+=1
            if c in countT and windows[c]==countT[c]:
                have+=1

            while have==need:
                if(r-l+1)<resLen:
                    res=[l,r]
                    resLen=r-l+1

                windows[s[l]]-=1
                if s[l] in countT and windows[s[l]]<countT[s[l]]:
                    have-=1
                l+=1
        l,r=res
        return s[l:r+1] if resLen !=len(s)+1 else ""