'''
Spiral Matrix (#54)

Given an rxc matrix, return all elements of the matrix in spiral order.

    [                    1 > 2 > 3
     [1, 2, 3],                  v
     [4, 5, 6],    =>    4 > 5   6    =>    [1, 2, 3, 6, 9, 8, 7, 4, 5]
     [7, 8, 9]           ^       v
    ]                    7 < 8 < 9

'''

# Time: O(r * c)
# Auxiliary space: O(1)
def spiral_order(matrix: list[list[int]]) -> list[int]:
    r, c = len(matrix) - 1, len(matrix[0])
    i, j = 0, -1  # start just left of (0, 0)
    result = []

    while True:
        if c <= 0: break
        for _ in range(c):
            j += 1
            result.append(matrix[i][j])
        c -= 1

        if r <= 0: break
        for _ in range(r):
            i += 1
            result.append(matrix[i][j])
        r -= 1

        if c <= 0: break
        for _ in range(c):
            j -= 1
            result.append(matrix[i][j])
        c -= 1

        if r <= 0: break
        for _ in range(r):
            i -= 1
            result.append(matrix[i][j])
        r -= 1

    return result

'''
Visit all unvisited cells in the row/column you are in. The number of unvisited
cells in the next row to be processed is one less than that of the current row
(and the same for columns).

You need to be able to turn a corner (e.g. enter from the left, visit, traverse
down). Thus, you should move first, then visit, which implies that you should
start off of the board.

    *    1 -> 2 -> 3 ->
    * -> 1 -> 2 -> 3
                   v
'''

# Time: O(r * c * min(r, c))
# Auxiliary space: O(r * c) (rebuilds matrix each rotation)
def spiral_order2(matrix: list[list[int]]) -> list[int]:
    result = []
    m = matrix.copy()  # copy will be destroyed during processing
    while m:
        result += m.pop(0)
        m = list(zip(*m))[::-1]  # rotate counterclockwise
    return result


if __name__ == '__main__':
    matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
    print(spiral_order(matrix))
