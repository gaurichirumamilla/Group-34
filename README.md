# Sudoku - Group 34

A Sudoku game made in Python with pygame. You pick a difficulty, fill in the empty squares, and the game tells you if you won.

To set it up you need Python 3.8 or newer and pygame. Install pygame with:

    pip install pygame

Then run the game from the project folder:

    python3 sudoku.py

How to play: pick Easy, Medium, or Hard on the start screen. 
Easy has 30 empty squares, Medium has 40, and Hard has 50. 
Click an empty square to select it and type a number from 1 to 9. 
You can also move between empty squares with the arrow keys. 
Once every square is filled, the game checks your answer and shows a win or lose screen. During a game, 

Reset clears your answers, Restart takes you back to the start screen, and Exit closes the game.

Files:
sudoku.py runs the game and handles the screens.
board.py holds the 9x9 board and checks the answer.
cell.py draws a single square.
sudoku_generator.py makes the puzzle.
test_sudoku.py has the tests.


The generator fills the three diagonal 3x3 boxes first, fills in the rest by backtracking, and then removes random squares based on the difficulty. It is adapted from the GeeksforGeeks article "Program for Sudoku Generator" by Aarti_Rathi and Ankur Trisal.
