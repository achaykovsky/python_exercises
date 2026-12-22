# Trivial Solution of the problem "Longest Palindromic Substring"

# Time Complexity: O(n^3) where n is the length of the input string
# Space Complexity: O(n) for the substring storage
def longestPalindrome(s: str) -> str:
    if not s:
        return ""

    n = len(s)
    longest = ""

    for i in range(n):
        for j in range(i, n):

            substring = s[i:j + 1]
            # Check if the substring is a palindrome
            if substring == substring[::-1]:
                if len(substring) > len(longest):
                    longest = substring

    return longest


if __name__ == '__main__':
    s = "babad"
    result = longestPalindrome(s)
    print(result)
