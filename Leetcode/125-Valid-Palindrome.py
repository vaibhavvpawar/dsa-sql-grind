"""
Leetcode 125. Valid Palindrome
https://leetcode.com/problems/valid-palindrome/

Problem:
A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.

Given a string s, return true if it is a palindrome, or false otherwise.

Examples:
- s = "A man, a plan, a canal: Panama" -> true, "amanaplanacanalpanama" is a palindrome.
- s = "race a car" -> false, "raceacar" is not a palindrome.
- s = " " -> true, s is an empty string "" after removing non-alphanumeric characters.
Since an empty string reads the same forward and backward, it is a palindrome.

Constraints:
- 1 <= s.length <= 2 * 10^5
- s consists only of printable ASCII characters.

"""
class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        Pattern: Opposite-end Two Pointers (l = 0, r = len(s) - 1).
        
        Key Detail: Skip non-alphanumeric chars (not s[l].isalnum()) inside while l < r, 
        then compare s[l].lower() == s[r].lower(). 
        
        Time O(N), Space O(1).
        """
        l, r = 0, len(s)-1
        while l < r:
            while l < r and not s[l].isalnum():
                l += 1
            while l < r and not s[r].isalnum():
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
        return True
                        


if __name__ == "__main__":
    # Test cases
    solution = Solution()

    #Test 1
    s = "A man, a plan, a canal: Panama"
    result1 = solution.isPalindrome(s)
    print(f'Test 1: {result1} (expected True)')

    # Test 2
    s = "race a car"
    result2 = solution.isPalindrome(s)
    print(f'Test 2: {result2} (expected False)')

    # Test 3
    s = " "
    result3 = solution.isPalindrome(s)
    print(f'Test 3: {result3} (expected True)')