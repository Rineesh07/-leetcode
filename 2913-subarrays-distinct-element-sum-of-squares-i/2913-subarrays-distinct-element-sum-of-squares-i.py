class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        summ = 0
        for i in range(len(nums)):
            for j in range(i,len(nums)):
                sub_arr = nums[i:j+1]
                sub_arr = set(sub_arr)
                print(sub_arr)
                n = len(sub_arr)
                summ += n ** 2
        return summ