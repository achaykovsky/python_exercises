import bisect


# Time Complexity: O(nlogn)
# Space Complexity: O(n)
def lengthOfLIS(nums):
    sub = []
    for num in nums:
        pos = bisect.bisect_left(sub, num)
        if pos == len(sub):
            sub.append(num)
        else:
            sub[pos] = num
    return len(sub)


if __name__ == '__main__':
    # nums = [10, 9, 2, 5, 3, 7, 101, 18]
    nums = [2, 3, 5, 1]
    result = lengthOfLIS(nums)
    print(result)
