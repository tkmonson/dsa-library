'''
Surrounded Regions (#130)

Given an mxn matrix board containing 'X's and 'O's, capture all regions that
are 4-directionally surrounded by 'X'. A region is captured by flipping all
'O's into 'X's in that surrounded region.

1 <= m, n <= 200
'''

from collections import deque

# Time: O(m * n)
# Auxiliary space: O(m * n)
def solve_bfs(board: list[list[str]]) -> None:
    m, n = len(board), len(board[0])

    def bfs(r, c):
        q = deque([(r, c)])
        board[r][c] = '#'  # mark Os connected to border with different value
        while q:
            r, c = q.popleft()
            for (dr, dc) in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and board[nr][nc] == 'O':
                    board[nr][nc] = '#'
                    q.append((nr, nc))

    # Explore top and bottom row
    for c in range(n):
        if board[0][c] == 'O':
            bfs(0, c)
        if board[m - 1][c] == 'O':
            bfs(m - 1, c)

    # Explore leftmost and rightmost column
    for r in range(1, m - 1):
        if board[r][0] == 'O':
            bfs(r, 0)
        if board[r][n - 1] == 'O':
            bfs(r, n - 1)

    # Explore whole grid and flip values
    for r in range(m):
        for c in range(n):
            if board[r][c] == 'O':
                board[r][c] = 'X'
            elif board[r][c] == '#':
                board[r][c] = 'O'

'''
It is better to check the neighbors before enqueuing them rather than checking
each cell on dequeue. This avoids the possibility of enqueuing the same cell
multiple times (even though duplicate cells would be skipped after the value is
changed the first time).
'''

# Time: O(m * n)
# Auxiliary space: O(m * n)
def solve_dfs(board: list[list[str]]) -> None:
    m, n = len(board), len(board[0])

    def dfs(r, c):
        stack = [(r, c)]
        board[r][c] = '#'
        while stack:
            r, c = stack.pop()
            for (dr, dc) in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and board[nr][nc] == 'O':
                    board[nr][nc] = '#'
                    stack.append((nr, nc))

    # Explore top and bottom row
    for c in range(n):
        if board[0][c] == 'O':
            dfs(0, c)
        if board[m - 1][c] == 'O':
            dfs(m - 1, c)

    # Explore leftmost and rightmost column
    for r in range(1, m - 1):
        if board[r][0] == 'O':
            dfs(r, 0)
        if board[r][n - 1] == 'O':
            dfs(r, n - 1)

    # Explore whole grid and flip values
    for r in range(m):
        for c in range(n):
            if board[r][c] == 'O':
                board[r][c] = 'X'
            elif board[r][c] == '#':
                board[r][c] = 'O'

'''
While marking cells on push does avoid duplicate cells in the stack, it
technically makes this search not a DFS. A true DFS only marks a cell when
exploring it (on pop), while this approach marks all of the neighbors at once.
So this search does not explore cells in DFS order, but this does not matter
for flood fill. It would matter for algorithms that rely on DFS order, like
cycle detection or topological sort.
'''

# Time: O(m * n)
# Auxiliary space: O(m * n)
def solve_dfs2(board: list[list[str]]) -> None:
    m, n = len(board), len(board[0])

    def dfs(r, c):
        if 0 <= r < m and 0 <= c < n and board[r][c] == 'O':
            board[r][c] = '#'
            dfs(r, c + 1)
            dfs(r + 1, c)
            dfs(r, c - 1)
            dfs(r - 1, c)

    # Explore top and bottom row
    for c in range(n):
        if board[0][c] == 'O':
            dfs(0, c)
        if board[m - 1][c] == 'O':
            dfs(m - 1, c)

    # Explore leftmost and rightmost column
    for r in range(1, m - 1):
        if board[r][0] == 'O':
            dfs(r, 0)
        if board[r][n - 1] == 'O':
            dfs(r, n - 1)

    # Explore whole grid and flip values
    for r in range(m):
        for c in range(n):
            if board[r][c] == 'O':
                board[r][c] = 'X'
            elif board[r][c] == '#':
                board[r][c] = 'O'

'''
Python has a default recursion limit of 1000, which could be a problem for the
largest input, a 200x200 board. To avoid this, allocate an explicit stack, like
in the previous DFS solution.
'''

if __name__ == '__main__':
    board = [['X','O','X','O','X','O'],
             ['O','X','O','X','O','X'],
             ['X','O','X','O','X','O'],
             ['O','X','O','X','O','X']]

    p = lambda b: '\n'.join([' '.join(row) for row in b])
    print(p(board) + '\n')
    solve_bfs(board)
    print(p(board))

'''
Because this problem involved islands, I knew that I would have to DFS/BFS
whenever I came across a potential island. So the general design would be to
linearly search through the board and perform a DFS whenever I came across
an 'O'. However, since an island consists of adjacent 'O's, I didn't want to
explore an island, traverse to an adjacent 'O' in the same island, and then
explore the same island. I avoided this problem by flipping 'O's to 'X's when I
determined that a region was surrounded or adding all of the coordinates of the
region to a set when I determined it was not surrounded. This solution worked
but was inefficient and inelegant.

Because a region of 'O's is surrounded if and only if none of its elements
exist on the borders of the board, one can explore all non-surrounded regions
of 'O's by traversing the borders of the board first and performing a DFS/BFS
at each encountered 'O'. Instead of keeping track of these regions in an
auxiliary set, it is more efficient to store this information in the board
itself by marking these regions with a third value like '#'. Then, one only
needs to linearly traverse the board, flipping 'O's to 'X's and '#'s to 'O's.
'''
