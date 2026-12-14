class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        WordSet = set(wordDict)
        n = len(s)
        dp = [False] *(len(s)+1)
        dp[0] = True
        for i in range(1,n+1):
            for j in range(i):
                if dp[j] and s[j:i] in WordSet:
                    dp[i] = True
                    break
        return dp[n]
       
        
            