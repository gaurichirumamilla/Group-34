import pygame
from sudoku_generator import SudokuGenerator
from board import Board

def main():
    sudoku_generator = None
    try:
        screen_mode= "welcome"

        pygame.init()
        screen = pygame.display.set_mode((800, 800))
        clock = pygame.time.Clock()
        pygame.display.set_caption("Sudoku")
        font = pygame.font.SysFont("Arial", 28)

        welcometext_surface = font.render("Welcome to Sudoku", True, (255, 255, 255))
        gamemode_surface = font.render("Select Game Mode:", True, (255, 255, 255))
        welcometext_rect = welcometext_surface.get_rect(center=(400, 150))
        gamemode_rect = gamemode_surface.get_rect(center=(400, 200))

        rect_easy = pygame.Rect(50, 250, 200, 60)
        rect_medium = pygame.Rect(300, 250, 200, 60)
        rect_hard = pygame.Rect(550, 250, 200, 60)

        default_color = (70, 130, 180)
        button_easy = font.render("Easy", True, (255, 255, 255))
        button_medium = font.render("Medium", True, (255, 255, 255))
        button_hard = font.render("Hard", True, (255, 255, 255))

        easy_text = button_easy.get_rect(center=rect_easy.center)
        medium_text = button_medium.get_rect(center=rect_medium.center)
        hard_text= button_hard.get_rect(center=rect_hard.center)

        sudoku_board = None
        number_board = None

        running = True
        mouse_pos= ()
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                #todo: capture keys
                #todo: make input in game
                if event.type == pygame.MOUSEBUTTONDOWN:

                    # 2. Check if it was the left mouse button (1 = left, 2 = middle, 3 = right)
                    if event.button == 1:
                        # 3. Check if the click happened inside your button's Rect
                        if screen_mode == "welcome" and rect_easy.collidepoint(event.pos):
                            screen_mode= "easy"
                        elif screen_mode == "welcome" and rect_medium.collidepoint(event.pos):
                            screen_mode = "medium"
                        elif screen_mode == "welcome" and rect_hard.collidepoint(event.pos):
                            screen_mode = "hard"
                        elif screen_mode != "welcome" and reset_rect.collidepoint(event.pos):
                           sudoku_board= Board(750, 750, screen,number_board)
                           sudoku_board.draw()
                        elif screen_mode != "welcome" and restart_rect.collidepoint(event.pos):
                           screen_mode= "welcome"
                           sudoku_board = None
                        elif screen_mode != "welcome" and exit_rect.collidepoint(event.pos):
                            running= False
                        elif screen_mode != "welcome":
                            mouse_pos = pygame.mouse.get_pos()
                            if mouse_pos != ():
                                selected_cell = sudoku_board.click(mouse_pos[0], mouse_pos[1])
                                isSelected= sudoku_board.select(selected_cell[0], selected_cell[1])
                                if isSelected:
                                    sudoku_board.draw()
                                    pygame.display.flip()
                                    user_input= input("Enter a number: ")
                                    sudoku_board.set_cell_value(selected_cell[0], selected_cell[1], user_input)
                                    sudoku_board.draw()
                                    #if sudoku_board.is_full():
                                        #if sudoku_board.check_board(sudoku_generator):
                                            #todo: game won screen mode
                                    #else:
                                            #todo: print game over screen mode




            # Clear screen
            screen.fill((30, 30, 30))
            if screen_mode == "welcome":
                #Display welcome message
                screen.blit(welcometext_surface,welcometext_rect)
                screen.blit(gamemode_surface, gamemode_rect)

                # Draw button rectangle
                pygame.draw.rect(screen, default_color, rect_easy, border_radius=10)
                pygame.draw.rect(screen, default_color, rect_medium, border_radius=10)
                pygame.draw.rect(screen, default_color, rect_hard, border_radius=10)

                # Draw button text on top
                screen.blit(button_easy, easy_text)
                screen.blit(button_medium, medium_text)
                screen.blit(button_hard, hard_text)

            else:
                if screen_mode == "easy":
                    if sudoku_board is None:
                        sudoku_generator = SudokuGenerator(9, 30)
                        number_board = generate_sudoku(sudoku_generator)
                        sudoku_board= Board(750, 750, screen,number_board)
                elif screen_mode == "medium":
                    if sudoku_board is None:
                        sudoku_generator = SudokuGenerator(9, 40)
                        number_board = generate_sudoku(sudoku_generator)
                        sudoku_board = Board(750, 750, screen, number_board)
                elif screen_mode == "hard":
                    if sudoku_board is None:
                        sudoku_generator = SudokuGenerator(9, 50)
                        number_board = generate_sudoku(sudoku_generator)
                        sudoku_board = Board(750, 750, screen, number_board)
                sudoku_board.draw()


                reset_rect = pygame.Rect(200, 755, 100, 40)
                restart_rect = pygame.Rect(350, 755, 100, 40)
                exit_rect = pygame.Rect(500, 755, 100, 40)
                reset_button = font.render("Reset", True, (255, 255, 255))
                restart_button = font.render("Restart", True, (255, 255, 255))
                exit_button = font.render("Exit", True, (255, 255, 255))
                reset_text= reset_button.get_rect(center=reset_rect.center)
                restart_text = restart_button.get_rect(center=restart_rect.center)
                exit_text = exit_button.get_rect(center=exit_rect.center)
                pygame.draw.rect(screen, default_color, reset_rect, border_radius=10)
                pygame.draw.rect(screen, default_color, restart_rect, border_radius=10)
                pygame.draw.rect(screen, default_color, exit_rect, border_radius=10)
                screen.blit(reset_button, reset_text)
                screen.blit(restart_button, restart_text)
                screen.blit(exit_button, exit_text)

            pygame.display.flip()

    finally:
        pygame.quit()

def generate_sudoku(sudoku_generator):
    sudoku_generator.fill_values()
    board = sudoku_generator.get_board()
    sudoku_generator.remove_cells()
    board = sudoku_generator.get_board()
    return board

if __name__ == "__main__":
    main()
