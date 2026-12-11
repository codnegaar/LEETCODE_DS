'''

Leetcode 3983 Subsequence After One Replacement
 
You are given two strings s and t consisting of lowercase English letters.

You may choose at most one index in s and replace the character at that index with any lowercase English letter.

Return true if it is possible to make s a subsequence of t; otherwise, return false.

 

Example 1:

Input: s = "cat", t = "chat"

Output: true

Explanation:

Replace s[1] from 'a' to 'h'. The resulting string is "cht".
"cht" is a subsequence of "chat" because we can match 'c', 'h', and 't' in order.
Example 2:

Input: s = "plane", t = "apple"

Output: false

Explanation:

The characters 'p', 'l', and 'e' can be matched in t, but the remaining characters cannot be matched while preserving the required order.
Even after replacing any one character in s, it is impossible to make s a subsequence of t.
 

Constraints:

1 <= s.length, t.length <= 105
s and t consist only of lowercase English letters.
'''


class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)

        if n > m:
            return False

        # prefix[i] = position in t where s[i] is matched
        # when matching s from the left
        prefix = [-1] * n

        j = 0
        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1

            if j == m:
                break

            prefix[i] = j
            j += 1

        # Already a subsequence
        if prefix[n - 1] != -1:
            return True

        # suffix[i] = position in t where s[i] is matched
        # when matching s from the right
        suffix = [-1] * n

        j = m - 1

        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1

            if j < 0:
                break

            suffix[i] = j
            j -= 1

        # Try replacing s[i]
        for i in range(n):
            # Prefix is s[:i]
            if i > 0 and prefix[i - 1] == -1:
                continue

            # Suffix is s[i+1:]
            if i < n - 1 and suffix[i + 1] == -1:
                continue

            # Position of prefix's last character
            left = prefix[i - 1] if i > 0 else -1

            # Position of suffix's first character
            right = suffix[i + 1] if i < n - 1 else m

            # Need at least one position for s[i]
            if right - left >= 2:
                return True

        return False
