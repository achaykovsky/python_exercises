from typing import List


# Time Complexity: O(m * n)
# Space Complexity: O(m * n)
def longestIncreasingPath(matrix: List[List[int]]) -> int:
    # Check if the matrix is empty or has no columns
    if not matrix or not matrix[0]:
        return 0

    rows, cols = len(matrix), len(matrix[0])

    # dp array to store the longest path length from each cell
    dp = [[-1] * cols for _ in range(rows)]

    result = 0

    # Iterate through DFS from each cell in the matrix
    for r in range(rows):
        for c in range(cols):
            result = max(result, dfs(r, c, matrix, dp))
    return result


def dfs(r: int, c: int, matrix: List[List[int]], dp: List[List[int]]) -> int:
    if dp[r][c] != -1:
        return dp[r][c]  # Return the cached result

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    max_length = 1  # Initialize length as 1 for the current cell

    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if (0 <= nr < len(matrix) and
                0 <= nc < len(matrix[0]) and
                matrix[nr][nc] > matrix[r][c]):
            # check if the next cell is within bounds and has a greater value
            max_length = max(max_length, 1 + dfs(nr, nc, matrix, dp))

    # Cache the result in the dp array
    dp[r][c] = max_length
    return max_length


if __name__ == '__main__':
    matrix = [
        [9, 9, 4],
        [6, 6, 8],
        [2, 1, 1]
    ]
    result = longestIncreasingPath(matrix)
    print(result)
