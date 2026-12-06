from typing import List


# Time Complexity: O(m * n * 3^k)
# Space Complexity: O(k) where k is the maximum length of the path
def longestIncreasingPath(matrix: List[List[int]]) -> int:
    if not matrix or not matrix[0]:
        return 0

    rows, cols = len(matrix), len(matrix[0])

    def dfs(r: int, c: int, prev: int) -> int:
        if (r < 0 or r >= rows or
                c < 0 or c >= cols or
                matrix[r][c] <= prev):  # Check bounds and increasing condition
            return 0
        curr = matrix[r][c]

        # Mark the cell as visited by temporarily changing its value
        return 1 + max(
            dfs(r + 1, c, curr),
            dfs(r - 1, c, curr),
            dfs(r, c + 1, curr),
            dfs(r, c - 1, curr),
        )

    max_len = 0
    for r in range(rows):
        for c in range(cols):
            # Start DFS from each cell
            # and find the longest increasing path

            max_len = max(max_len, dfs(r, c, -float('inf')))

    return max_len


if __name__ == '__main__':
    matrix = [
        [9, 9, 4],
        [6, 6, 8],
        [2, 1, 1]
    ]
    result = longestIncreasingPath(matrix)
    print(result)
