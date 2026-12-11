'''
Letter Combinations of a Phone Number (#17)

Given a string containing digits from 2-9 inclusive, return, in any order, all
possible letter combinations that the number could represent, according to the
standardized mapping of digits to letters as seen on telephone keypads:

    2: abc, 3: def, 4: ghi, 5: jkl, 6: mno, 7: pqrs, 8: tuv, 9: wxyz

1 <= digits.length <= 4
'''

from collections import deque
from itertools import product

# Time: O(n * 4^n) (up to 4^n combinations, each of length n)
# Auxiliary space: O(n * 4^n)
def letter_combinations_bfs(digits: str) -> list[str]:
    letters = { '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
                '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'
    }

    combs = deque([''])
    for digit in digits:
        for _ in range(len(combs)):
            comb = combs.popleft()
            for letter in letters[digit]:
                combs.append(comb + letter)

    return list(combs)


# Time: O(n * 4^n)
# Auxiliary space: O(n) (stack space + s)
def letter_combinations_dfs(digits: str) -> list[str]:
    letters = { '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
                '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'
    }

    combs = []
    s = []
    def backtrack(i):
        if i == len(digits):
            combs.append(''.join(s))
            return
        for letter in letters[digits[i]]:
            s.append(letter)
            backtrack(i + 1)
            s.pop()

    backtrack(0)
    return combs


# Time: O(n * 4^n)
# Auxiliary space: O(n)
def letter_combinations_fancy(digits: str) -> list[str]:
    letters = { '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
                '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'
    }

    a = [letters[d] for d in digits]
    return list(map(''.join, product(*a)))


if __name__ == '__main__':
    digits = '23'
    print(letter_combinations_fancy(digits))

