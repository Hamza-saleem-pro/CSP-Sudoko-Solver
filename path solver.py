def solve(board):

    def is_consistent(board, row, col, val):
        # Row & Column check
        for i in range(9):
            if board[row][i] == val or board[i][col] == val:
                return False

        # 3x3 box check
        start_row, start_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(start_row, start_row + 3):
            for j in range(start_col, start_col + 3):
                if board[i][j] == val:
                    return False

        return True

    def find_empty(board):
        for i in range(9):
            for j in range(9):
                if board[i][j] == 0:
                    return i, j
        return None

    def get_neighbors(r, c):
        neighbors = set()

        # Row & column
        for i in range(9):
            if i != c:
                neighbors.add((r, i))
            if i != r:
                neighbors.add((i, c))

        # Box
        sr, sc = 3 * (r // 3), 3 * (c // 3)
        for i in range(sr, sr + 3):
            for j in range(sc, sc + 3):
                if (i, j) != (r, c):
                    neighbors.add((i, j))

        return list(neighbors)

    def get_domains(board):
        domains = {}
        for r in range(9):
            for c in range(9):
                if board[r][c] == 0:
                    domains[(r, c)] = [
                        v for v in range(1, 10)
                        if is_consistent(board, r, c, v)
                    ]
                else:
                    domains[(r, c)] = [board[r][c]]
        return domains

    def revise(domains, xi, xj):
        revised = False
        for x in domains[xi][:]:
            # remove x if no valid y exists
            if not any(x != y for y in domains[xj]):
                domains[xi].remove(x)
                revised = True
        return revised

    def ac3(domains):
        queue = []

        for r in range(9):
            for c in range(9):
                for neighbor in get_neighbors(r, c):
                    queue.append(((r, c), neighbor))

        while queue:
            xi, xj = queue.pop(0)

            if revise(domains, xi, xj):
                if not domains[xi]:
                    return False

                for neighbor in get_neighbors(xi[0], xi[1]):
                    if neighbor != xj:
                        queue.append((neighbor, xi))

        return True

    stats = {"calls": 0, "fails": 0}

    def backtrack(board):
        stats["calls"] += 1

        empty = find_empty(board)
        if not empty:
            return True

        row, col = empty

        for val in range(1, 10):
            if is_consistent(board, row, col, val):
                board[row][col] = val

                domains = get_domains(board)
                if ac3(domains):
                    if backtrack(board):
                        return True

                board[row][col] = 0

        stats["fails"] += 1
        return False

    if backtrack(board):
        return board, stats["calls"], stats["fails"]

    return None, stats["calls"], stats["fails"]


# ---------------- Utility Functions ---------------- #

def print_board(board):
    for row in board:
        print(" ".join(map(str, row)))


def load_board(filename):
    board = []
    with open(filename, 'r') as f:
        for line in f:
            board.append([int(c) for c in line.strip()])
    return board


# ---------------- MAIN ---------------- #

if __name__ == "__main__":

    files = ["easy.txt", "medium.txt", "hard.txt", "veryhard.txt"]

    for file in files:
        print(f"\n===== Solving {file} =====")

        board = load_board(file)
        result, calls, fails = solve(board)

        if result:
            print("\nSolution:")
            print_board(result)
            print(f"\nBacktrack Calls: {calls}")
            print(f"Backtrack Failures: {fails}")
        else:
            print("No solution found.")