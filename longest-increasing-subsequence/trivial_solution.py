def is_increasing(subseq):
    for i in range(1, len(subseq)):
        if subseq[i] <= subseq[i - 1]:
            return False
    return True


# Time complexity: O(2^n * n)
# Space complexity: O(n)
def lengthOfLIS(nums):
    max_len = [0]

    def backtrack(index, subseq):
        if index == len(nums):
            if is_increasing(subseq):
                max_len[0] = max(max_len[0], len(subseq))
            return

        # Include nums[index]
        backtrack(index + 1, subseq + [nums[index]])
        # Exclude nums[index]
        backtrack(index + 1, subseq)

    backtrack(0, [])
    return max_len[0]


if __name__ == '__main__':
    nums = [10, 9, 2, 5, 3, 7, 101, 18]
    result = lengthOfLIS(nums)
    print(result)
