class Solution:

    def encode(self, strs: List[str]) -> str:
        parts = []
        for s in strs:
            chunk = str(len(s)) + "#" + s   # f"{len(s)}#{s}" 的等价写法
            parts.append(chunk)
        return "".join(parts)

    def decode(self, s: str) -> List[str]:
        res=[]
        i=0
        while i<len(s):
            j=i
            while s[j]!="#":
                j+=1
            length=int(s[i:j])
            res.append(s[j+1:j+1+length])
            i=j+1+length
        return res
