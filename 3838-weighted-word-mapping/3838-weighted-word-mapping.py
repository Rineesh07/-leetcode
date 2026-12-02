class Solution:
    def mapWordWeights(self, words: List[str], weights: List[int]) -> str:
        a = 'zyxwvutsrqponmlkjihgfedcba'
        b = ''

        for word in words :
            summ = 0
            for ch in word:
                summ += weights[ord(ch) - 97]
            res = summ % 26
            print(res)
            b += a[res]
        return b