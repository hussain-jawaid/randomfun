"""Backtracking solver for the 16-diagonals puzzle.

A 5x5 grid of cells is filled by placing 16 diagonals, one per chosen cell,
so that no two diagonals touch at any shared corner.
"""

from typing import List, Optional, Tuple


Point = Tuple[int, int]


def corner_set(row: int, col: int, orientation: Optional[str]) -> set[Point]:
    """Return the two lattice vertices used by a diagonal in a cell."""
    if orientation is None:
        return set()
    if orientation == "\\":
        return {(row, col), (row + 1, col + 1)}
    if orientation == "/":
        return {(row, col + 1), (row + 1, col)}
    raise ValueError(f"Unsupported orientation: {orientation}")


def can_place(board: List[List[Optional[str]]], row: int, col: int, orientation: str) -> bool:
    """Check whether a diagonal can be added without touching existing ones."""
    current_corners = corner_set(row, col, orientation)
    for r in range(len(board)):
        for c in range(len(board[r])):
            existing = board[r][c]
            if existing is None:
                continue
            if corner_set(r, c, existing) & current_corners:
                return False
    return True


def solve(rows: int = 5, cols: int = 5, target: int = 16) -> List[List[Optional[str]]]:
    """Return one valid arrangement with exactly target diagonals."""
    board: List[List[Optional[str]]] = [[None for _ in range(cols)] for _ in range(rows)]

    def backtrack(index: int, placed: int) -> bool:
        if placed == target:
            return True
        if index == rows * cols:
            return False
        if placed + (rows * cols - index) < target:
            return False

        row, col = divmod(index, cols)

        # Try leaving this cell empty.
        if backtrack(index + 1, placed):
            return True

        # Try placing a diagonal in this cell.
        for orientation in ("/", "\\"):
            if can_place(board, row, col, orientation):
                board[row][col] = orientation
                if backtrack(index + 1, placed + 1):
                    return True
                board[row][col] = None

        return False

    if not backtrack(0, 0):
        raise RuntimeError("No solution exists for the requested grid")
    return board


def print_solution(board: List[List[Optional[str]]]) -> None:
    print("One valid arrangement is:")
    for row in board:
        print(" ".join(cell if cell is not None else "." for cell in row))


if __name__ == "__main__":
    board = solve()
    print_solution(board)
    print(f"Placed diagonals: {sum(cell is not None for row in board for cell in row)}")
