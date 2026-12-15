class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        alpha = 'abcdefghijklmnopqrstuvwxyz'
        d = {}
        for ch in sentence:
            if ch in d:
                d[ch] += 1
            else:
                d[ch] = 1
        for ch in alpha:
            if ch not in d:
                return False
        return True