class Solution:
    def replaceDigits(self, s: str) -> str:
        ans = [ch for ch in s]
        for i in range(1, len(s), 2):
            #print(ord(s[i-1])+int(s[i]))
            ans[i]= chr(ord(s[i-1])+int(s[i]))
        return "".join(ans)
        