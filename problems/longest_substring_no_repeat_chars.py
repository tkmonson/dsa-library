'''
Longest Substring Without Repeating Characters (#3)

Given a string s, find the length of the longest substring without repeating
characters.
'''

# Time: O(n)
# Auxiliary space: O(1) (fixed char set)
def length_of_longest_substring(s: str) -> int:
    window = set()
    left = max_length = 0

    for right in range(len(s)):
        while s[right] in window:
            window.remove(s[left])
            left += 1
        window.add(s[right])
        max_length = max(max_length, right - left + 1)

    return max_length

'''
Note that the right bound always moves (for loop). It must increment, and it
does this by conditionally moving the left bound such that the "no duplicates
in the window" invariant is maintained (while loop).
'''

if __name__ == '__main__':
    s = 'jvnoqeiadfovjoasadfjowlasdkonvwoiajdovinowasldkjjvnowqhbfdswk'
    print(length_of_longest_substring(s))
