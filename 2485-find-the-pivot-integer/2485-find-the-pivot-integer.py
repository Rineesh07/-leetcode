class Solution:
    def pivotInteger(self, n: int) -> int:
        arr = []
        prefix = []
        i = 1
        while i < n + 1:
            arr.append(i)
            i += 1
        print(arr)
        left_sum = 0 
        right_sum = sum(arr)
        suffix = [right_sum]
        for num in arr:
            left_sum += num
            prefix.append(left_sum)
        for num in arr:
            right_sum -= num
            suffix.append(right_sum)
        suffix = suffix[:n]
        for i in range(n): 
            if prefix[i] == suffix[i]:
                return i + 1
        return -1
        


