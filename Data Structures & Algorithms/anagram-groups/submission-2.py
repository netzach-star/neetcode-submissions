class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        out=[]
        dict=defaultdict(list)
        for str in strs:
            cnt=[0]*26
            for s in str:
                cnt[ord(s)-ord("a")]+=1
            dict[tuple(cnt)].append(str)
        return list(dict.values())
        