class Solution:
    from collections import Counter
    def minDeletion(self, s: str, k: int) -> int:
        d = Counter(s)
        sum = 0
        count = 0
        ds = dict(sorted(d.items(), key=lambda item: item[1], reverse=True))
        for key, v in ds.items():
            if(count<k):
                sum+=v
                count+=1
                #print(sum, count)
            else:
                break
        return len(s)-sum


        