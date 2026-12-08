
class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)

        left_sum = 0
        min_diff = float('inf')
        result = 0

        for i in range(n):
            left_sum += nums[i]

            left_avg = left_sum // (i + 1)

            right_count = n - i - 1

            if right_count == 0:
                right_avg = 0
            else:
                right_avg = (total_sum - left_sum) // right_count

            avg_diff = abs(left_avg - right_avg)

            if avg_diff < min_diff:
                min_diff = avg_diff
                result = i

        return result
