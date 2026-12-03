class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        stbi = bin(start)
        gobi = bin(goal)
        stbi = stbi[2:]
        gobi = gobi[2:]
        zero_add = abs(len(stbi)-len(gobi))
        # print(stbi,gobi)
        if len(stbi) != len(gobi):
            if len(stbi) < len(gobi):
                stbi = zero_add * '0' + stbi
            else:
                gobi = zero_add * '0'+gobi
        print(stbi,gobi)
        unmatched = 0
        for i in range(len(gobi)):
            if stbi[i] != gobi[i]:
                unmatched += 1
        return unmatched
        