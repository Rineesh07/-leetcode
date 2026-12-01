class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
        d = {}
        alpha = 'abcdefghijklmnopqrstuvwxyz'
        i = 0
        for ch in key:
            if ch != ' ' and ch not in d:
                d[ch] = alpha[i]
                i += 1
        result = ""
        print(d)
        for ch in message :
            if ch == ' ':
                result += ' '
            else:
                result += d[ch]
        return result