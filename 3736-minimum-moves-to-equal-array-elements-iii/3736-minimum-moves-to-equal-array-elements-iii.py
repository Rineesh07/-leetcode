class Solution:
    def minMoves(self, nums: List[int]) -> int:
        max_num = max(nums)
        moves = 0
        for n in nums:
            if n != max_num:
                moves += max_num - n
        return moves