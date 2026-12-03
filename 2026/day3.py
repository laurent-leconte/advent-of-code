from utils import read_input, to_board

def part1() -> int:
    m, n, board = to_board(read_input(3))
    print(m, n)
    count_squares = 0
    for i in range(m-1):
        for j in range(n-1):
            if board[i][j] == '#':
                # check for squares
                diag_size = min(m-i, n-j)
                for k in range(1, diag_size):
                    if (board[i + k][j + k] == '#' and
                        board[i + k][j] == '#' and
                        board[i][j + k] == '#'):
                        count_squares += 1

    return count_squares

if __name__ == '__main__':
    print("Part 1:", part1())