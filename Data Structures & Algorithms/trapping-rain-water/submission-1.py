class Solution:
    def trap(self, height: List[int]) -> int:
        l,r=0,len(height)-1
        Lmax,Rmax=height[l],height[r]
        ans=0

        while l<r:
            Lmax=max(height[l],Lmax)
            Rmax=max(height[r],Rmax)
            if Rmax >= Lmax:
                ans+=(Lmax-height[l])
                l+=1   
            else:
                ans+=(Rmax-height[r])
                r-=1

        return ans