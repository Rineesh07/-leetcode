class Solution:
    def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
        arr.sort()
        diff = []
        for i in range(len(arr)-1):
            d = abs(arr[i] - arr[i+1])
            diff.append(d)
            print(diff)
            differ = set(diff)
        if len(differ) == 1:
            return True
        else:
            return False