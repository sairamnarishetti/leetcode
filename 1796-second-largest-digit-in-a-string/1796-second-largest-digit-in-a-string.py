class Solution:
    def secondHighest(self, s: str) -> int:
        lst = []
        for i in s:
            if i.isdigit():
                lst.append(int(i))
        set_a = set(lst)
        list_a = list(set_a)
        list_a.sort()
        if len(list_a) <2:
            return -1
        return list_a[-2]
        
        