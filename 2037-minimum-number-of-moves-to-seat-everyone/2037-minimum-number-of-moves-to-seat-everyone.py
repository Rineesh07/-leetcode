class Solution:
    def minMovesToSeat(self, seats: list[int], students: list[int]) -> int:
        seats.sort()
        students.sort()
        print(seats)
        print(students)
        diff = 0
        ans = 0
        for i in range(len(seats)):
            diff = abs(seats[i] - students[i])
            ans += diff
        return ans