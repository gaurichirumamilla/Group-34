import copy

import pygame
from sudoku_generator import SudokuGenerator
from cell import Cell
class Board:

    def __init__(self, width, height, screen, removed_cells):
        self.width = width
        self.height = height
        self.screen = screen
        self.use_width = int(self.width / 9)
        self.use_height = int(self.height / 9)
        self.cell_array = None
        self.sudoku_generator = SudokuGenerator(9,removed_cells)
        self.solution_board = copy.deepcopy(self.generate_solution_sudoku())
        self.user_board = self.generate_user_board()
        self.original_board= copy.deepcopy(self.user_board)


    def reset_board(self):
        self.user_board = copy.deepcopy(self.original_board)
        self.sudoku_generator.board = self.user_board
        self.cell_array = None



    def generate_solution_sudoku(self):
        self.sudoku_generator.fill_values()
        return self.sudoku_generator.get_board()

    def generate_user_board(self):
        self.sudoku_generator.remove_cells()
        return self.sudoku_generator.get_board()


    def draw(self):
        if self.cell_array is None:
            self.cell_array = [[None for _ in range(9)] for _ in range(9)]
            for i in range(1,10):
                for j in range(1,10):
                    cell_obj = Cell(self.user_board[i-1][j-1],i,j,self.screen)
                    cell_obj.draw(self.use_width,self.use_height)
                    self.cell_array[i-1][j-1] = cell_obj
        else:
            cell_selected= None
            selected_row = 0
            selected_col = 0
            for i in range(1,10):
                for j in range(1,10):
                    cell_obj = self.cell_array[i-1][j-1]
                    cell_obj.draw(self.use_width,self.use_height,False)
                    if cell_obj.selected:
                        selected_row = i
                        selected_col = j
                        cell_selected= cell_obj
            if cell_selected != None:
                    cell_selected.draw(self.use_width, self.use_height, True)

    def set_cell_value(self,row,col,value):
        number_board= self.sudoku_generator.get_board()
        number_board[row-1][col-1] = int(value)
        self.sudoku_generator.board = number_board
        cell_obj= self.cell_array[row-1][col-1]
        cell_obj.set_sketched_value(value)
        cell_obj.selected = False

    def check_sketched(self,row, col):
        return self.cell_array[row-1][col-1].isSketched

    def deselect(self,row, col):
        cell_obj = self.cell_array[row - 1][col - 1]
        if cell_obj.isSketched:
            cell_obj.draw(self.use_width, self.use_height, False)
            cell_obj.selected = False
            self.cell_array[row - 1][col - 1] = cell_obj
        return cell_obj.isSketched



    def select(self, row, col):
        if not (1 <= row <= 9 and 1 <= col <= 9):
            return False
        for cell_row in self.cell_array:
            for cell in cell_row:
                cell.selected = False
        cell_obj = self.cell_array[row-1][col-1]
        cell_obj.selected = True
        return True

    

    def click(self, x, y):
        if 0 < x < self.use_width * 9 and 0 < y < self.use_height * 9:
            answer_col = x / self.use_width
            col = answer_col + 1
            answer_row = y / self.use_height
            row = answer_row + 1
            return (int(row),int(col))
        else:
            return None

    def clear(self, row, col):
        self.cell_array[row-1][col-1].set_cell_value(0)
        self.sudoku_generator.board[row-1][col-1] = 0

    def is_full(self):
        for i in range(0,9):
            for j in range(0,9):
                if  self.cell_array[i][j].value == 0:
                    return False
        return True

    def check_board(self):
        return self.solution_board == self.sudoku_generator.get_board()





