from utils import read_input, to_board


def check_square(board, m, n, x, y, a, b) -> bool:
    """ Checks (x,y) and (x+a,y+b) define the upper edge
    of a (potentially rotated) square. """
    def check_constraints(x ,y) -> bool:
        return 0 <= x < m and 0 <= y < n and board[x][y] == '#'
    
    x1, y1 = x + a, y + b
    x2, y2 = x1 + b, y1 - a
    x3, y3 = x2 - a, y2 - b
    return all((check_constraints(x1, y1),
            check_constraints(x2, y2),
            check_constraints(x3, y3)))

def part1_old() -> set[tuple[int,int,int,int]]:
    m, n, board = to_board(read_input(3))
    print(m, n)
    squares = set()
    for i in range(m-1):
        for j in range(n-1):
            if board[i][j] == '#':
                # check for squares
                max_size = min(m - i, n - j)
                for k in range(1, max_size):
                    if (board[i + k][j + k] == '#' and
                        board[i + k][j] == '#' and
                        board[i][j + k] == '#'):
                        squares.add((i,j,i+k,j+k))

    return squares

def count_squares(board, rotated=False) -> set[tuple[int,int,int,int]]:
    m = len(board)
    n = len(board[0])
    print(m, n)
    squares = set()
    for i in range(m-1):
        for j in range(n-1):
            if board[i][j] == '#':
                # check for squares
                max_size = min(m - i, n - j)
                for b in range(1, max_size):
                    if check_square(board, m, n, i, j, 0, b):
                        squares.add((i,j,i+b,j+b))
                    if rotated:
                        for a in range(1, n):
                            if check_square(board, m, n, i, j, a, b):
                                squares.add((i,j,i+a+b,j+b-a))

    return squares

example = """#######
#######
#######
#######
#######
#######
#######"""

if __name__ == '__main__':
    _, _, board = to_board(read_input(3))
    # board = example.split("\n")
    print("Part 1:", len(count_squares(board)))
    print("Part 2:", len(count_squares(board, rotated=True)))