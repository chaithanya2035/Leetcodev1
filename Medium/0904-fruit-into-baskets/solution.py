class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        max_len = 0
        j = 0
        i = 0
        dic = {}
        while i < len(fruits):
            dic[fruits[i]] = dic.get(fruits[i],0)+1
            if len(dic)>2:
                dic[fruits[j]] -= 1
                if dic[fruits[j]] == 0:
                    del dic[fruits[j]]
                j += 1

            if len(dic) <= 2:
                max_len = max(max_len,i-j+1)
            i += 1

        return max_len
