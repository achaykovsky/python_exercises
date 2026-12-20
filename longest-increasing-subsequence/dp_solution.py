from typing import List


# Time Complexity: O(n^2)
# Space Complexity: O(n) - for the dp array
def lengthOfLIS(nums: List[int]) -> int:
    if not nums:
        return 0
    n = len(nums)
    dp = [1] * n  # Initialize the dp array with 1s
    for i in range(1, n):
        for j in range(i):
            if nums[i] > nums[j]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)  # The maximum value in dp will be the length of the longest increasing subsequence


if __name__ == '__main__':
    nums = [10, 9, 2, 5, 3, 7, 101, 18]
    result = lengthOfLIS(nums)
    print(result)
