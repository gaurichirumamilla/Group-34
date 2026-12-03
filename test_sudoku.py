import random
import unittest
from sudoku_generator import SudokuGenerator

# a known solved board I found online.
SOLVED = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9],
]


class TestSudoku(unittest.TestCase):

    def test_is_valid(self):
        gen = SudokuGenerator(9, 30)
        gen.board = [row[:] for row in SOLVED]
        gen.board[0][0] = 0
        self.assertTrue(gen.is_valid(0, 0, 5))
        self.assertFalse(gen.is_valid(0, 0, 3))

    def test_generator(self):
        random.seed(1)
        gen = SudokuGenerator(9, 40)
        gen.fill_values()
        board = gen.get_board()
        for i in range(9):
            row = board[i]
            col = [board[r][i] for r in range(9)]
            self.assertEqual(sorted(row), list(range(1, 10)))
            self.assertEqual(sorted(col), list(range(1, 10)))

        gen.remove_cells()
        empty = sum(row.count(0) for row in gen.get_board())
        self.assertEqual(empty, 40)


if __name__ == "__main__":
    unittest.main()
