class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        fm = defaultdict(int)
        for s in arr:
            fm[s] +=1
        for key,val in fm.items():
            if val != 1:
                continue
            k-=1
            if k == 0:
                return key
        return ""
       