from typing import List


# Time Complexity: O(n*logn)
# Space Complexity: O(n)
def lengthOfLIS(nums: List[int]) -> int:
    if not nums:
        return 0

    sub = []  # This will store the smallest tail of all increasing subsequences of different lengths

    for num in nums:
        # Use binary search to find the insertion point
        left, right = 0, len(sub)
        while left < right:
            mid = (left + right) // 2
            if sub[mid] < num:
                left = mid + 1
            else:
                right = mid

        # If left is equal to the length of sub, it means num is larger than any element in sub
        if left == len(sub):
            sub.append(num)
        else:
            sub[left] = num  # num is smaller and can lead to a longer increasing subsequence

    return len(sub)


if __name__ == '__main__':
    # nums = [10, 9, 2, 5, 3, 7, 101, 18]
    nums = [2, 3, 5, 1]
    result = lengthOfLIS(nums)
    print(result)
