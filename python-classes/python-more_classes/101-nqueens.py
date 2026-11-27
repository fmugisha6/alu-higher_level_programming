#!/usr/bin/python3
"""Solves the N queens problem using backtracking."""
import sys


def solve(n):
    """Print every solution of the N queens problem for an n x n board."""
    cols = set()
    diag1 = set()  # row - col is constant along one diagonal
    diag2 = set()  # row + col is constant along the other
    placed = []

    def place(row):
        if row == n:
            print([[r, c] for r, c in enumerate(placed)])
            return
        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            placed.append(col)
            place(row + 1)
            placed.pop()
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)

    place(0)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: nqueens N")
        sys.exit(1)
    try:
        n = int(sys.argv[1])
    except ValueError:
        print("N must be a number")
        sys.exit(1)
    if n < 4:
        print("N must be at least 4")
        sys.exit(1)
    solve(n)
