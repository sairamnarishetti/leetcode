class Solution:
    def secondHighest(self, s: str) -> int:
        list_a = []
        for i in s:
            if i.isdigit():
                list_a.append(int(i))
        
        list_a.sort()
        c=1
        dict_a = {}
        for i in list_a:
            if i not in dict_a:
                dict_a[i]=c 
                c+=1
        res = list(dict_a.items())
        if len(res) <2:
            return -1
        return res[-2][0]
        
        