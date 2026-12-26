class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        sm = []
        for i in bulbs:
            if i not in sm:
                sm.append(i)
            else:
                sm.remove(i)
                i+=1
        sm.sort()
        return sm





        