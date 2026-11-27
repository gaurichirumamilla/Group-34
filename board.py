import pygame
from sudoku_generator import SudokuGenerator
from cell import Cell
class Board:

    def __init__(self, width, height, screen, board):
        self.width = width
        self.height = height
        self.screen = screen
        self.use_width = int(self.width / 9)
        self.use_height = int(self.height / 9)
        self.cell_array = None
        self.board = board

    def draw(self):
        if self.cell_array is None:
            self.cell_array = [[None for _ in range(9)] for _ in range(9)]
            for i in range(1,10):
                for j in range(1,10):
                    cell_obj = Cell(self.board[i-1][j-1],i,j,self.screen)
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
                if cell_selected.value == 0:
                    cell_selected.draw(self.use_width, self.use_height, True)

    def set_cell_value(self,row,col,value):
        cell_obj= self.cell_array[row-1][col-1]
        cell_obj.set_sketched_value(value)
        cell_obj.selected = False


    def select(self, row, col):
        cell_obj = self.cell_array[row-1][col-1]
        if cell_obj.isSketched:
            cell_obj.draw(self.use_width,self.use_height,True)
            self.cell_array[row-1][col-1] = cell_obj
        return cell_obj.isSketched

    def click(self, x, y):
        if 0 < x < self.width and 0 < y < self.height:
            answer_col = x / self.use_width
            col = answer_col + 1
            answer_row = y / self.use_height
            row = answer_row + 1
            return (int(row),int(col))
        else:
            return None

    def clear(self, row, col):
        self.cell_array[row-1][col-1].set_cell_value(0)

    def is_full(self):
        for i in range(0,9):
            for j in range(0,9):
                if  self.cell_array[i][j].value == 0:
                    return False
        return True

    def check_board(self, sudoku_generator):
        for i in range(0,9):
            for j in range(0,9):
                if not sudoku_generator.isvalid(i+1,j+1, self.cell_array[i][j].value ):
                    return False
        return True





