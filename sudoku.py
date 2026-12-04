import pygame
from board import Board

def main():
    try:
        screen_mode= "welcome"

        pygame.init()
        screen = pygame.display.set_mode((800, 800))
        pygame.display.set_caption("Sudoku")
        font = pygame.font.SysFont("Arial", 28)

        welcometext_surface = font.render("Welcome to Sudoku", True, (0,0,0))
        gamemode_surface = font.render("Select Game Mode:", True, (0,0,0))
        welcometext_rect = welcometext_surface.get_rect(center=(400, 150))
        gamemode_rect = gamemode_surface.get_rect(center=(400, 200))

        winscreen_surface = font.render("Game Won!", True, (0,0,0))
        winscreen_rect = winscreen_surface.get_rect(center=(400, 300))

        losescreen_surface = font.render("Game Over :(", True, (0,0,0))
        losescreen_rect = losescreen_surface.get_rect(center=(400, 300))




        rect_easy = pygame.Rect(50, 250, 200, 60)
        rect_medium = pygame.Rect(300, 250, 200, 60)
        rect_hard = pygame.Rect(550, 250, 200, 60)

        default_color = (255,117,24)
        button_easy = font.render("Easy", True, (0,0,0))
        button_medium = font.render("Medium", True, (0,0,0))
        button_hard = font.render("Hard", True, (0,0,0))

        easy_text = button_easy.get_rect(center=rect_easy.center)
        medium_text = button_medium.get_rect(center=rect_medium.center)
        hard_text= button_hard.get_rect(center=rect_hard.center)

        sudoku_board = None
        number_board = None

        selected_row = 0
        selected_col = 0
        running = True
        mouse_pos= ()
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                if event.type == pygame.MOUSEBUTTONDOWN:

                    # 2. Check if it was the left mouse button (1 = left, 2 = middle, 3 = right)
                    if event.button == 1:
                        # 3. Check if the click happened inside your button's Rect
                        if screen_mode == "welcome" and (
                            rect_easy.collidepoint(event.pos)
                            or rect_medium.collidepoint(event.pos)
                            or rect_hard.collidepoint(event.pos)
                        ):
              
                            if rect_easy.collidepoint(event.pos):
                                game_mode = "easy"
                                removed_cells = 30
                            elif rect_medium.collidepoint(event.pos):
                                game_mode = "medium"
                                removed_cells = 40
                            else: 
                                game_mode = "hard"
                                removed_cells = 50
                            
                            sudoku_board = Board(750, 750, screen, removed_cells)
                            sudoku_board.draw()

                            reset_rect = pygame.Rect(200, 755, 100, 40)
                            restart_rect = pygame.Rect(350, 755, 100, 40)
                            exit_rect = pygame.Rect(500, 755, 100, 40)

                            screen_mode = "game"
              
                        elif screen_mode == "game" and reset_rect.collidepoint(event.pos):
                            sudoku_board.reset_board()
                            selected_row = 0
                            selected_col = 0
                            sudoku_board.draw()
                        elif screen_mode in ("game", "lose") and restart_rect.collidepoint(event.pos):
                            screen_mode= "welcome"
                            sudoku_board = None
                            selected_row = 0
                            selected_col = 0
                        elif screen_mode in ("game", "win") and exit_rect.collidepoint(event.pos):
                            running= False
                        elif screen_mode == "game":
                            mouse_pos = event.pos
                            if mouse_pos != ():
                                selected_cell = sudoku_board.click(mouse_pos[0], mouse_pos[1])
                                if selected_cell is None:
                                    continue

                                if selected_row != 0 and selected_col != 0:
                                    sudoku_board.deselect(selected_row, selected_col)
                                    sudoku_board.draw()
                                    pygame.display.flip()

                                isSelected= sudoku_board.select(selected_cell[0], selected_cell[1])
                                if isSelected:
                                    selected_row = selected_cell[0]
                                    selected_col = selected_cell[1]
                                    sudoku_board.draw()
                                    pygame.display.flip()

                elif event.type == pygame.KEYDOWN:
                    if screen_mode == "game" and selected_row != 0 and selected_col != 0:

                        if pygame.K_1 <= event.key <= pygame.K_9:
                            sudoku_board.set_cell_value(selected_row, selected_col, event.key-pygame.K_0)
                          
                        elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                            if sudoku_board.place_number(selected_row, selected_col):
                                if sudoku_board.is_full():
                                    if sudoku_board.check_board():
                                        exit_rect = pygame.Rect(300, 350, 200, 60)
                                        screen_mode= "win"
                                    else:
                                        restart_rect = pygame.Rect(350, 350, 200, 60)
                                        screen_mode= "lose"

                        elif event.key == pygame.K_BACKSPACE or event.key == pygame.K_DELETE:
                            sudoku_board.clear(selected_row, selected_col)

                        elif event.key == pygame.K_UP:
                            if selected_row > 1:
                                sudoku_board.deselect(selected_row, selected_col)
                                sudoku_board.draw()
                                pygame.display.flip()
                                isSelected = sudoku_board.select(selected_row - 1, selected_col)
                                if isSelected:
                                    selected_row = selected_row - 1
                                    selected_col = selected_col
                                    sudoku_board.draw()
                                    pygame.display.flip()

                        elif event.key == pygame.K_DOWN:
                            if selected_row < 9:
                                sudoku_board.deselect(selected_row, selected_col)
                                sudoku_board.draw()
                                pygame.display.flip()
                                isSelected = sudoku_board.select(selected_row + 1, selected_col)
                                if isSelected:
                                    selected_row = selected_row + 1
                                    selected_col = selected_col
                                    sudoku_board.draw()
                                    pygame.display.flip()

                        elif event.key == pygame.K_LEFT:
                            if selected_col > 1:
                                sudoku_board.deselect(selected_row, selected_col)
                                sudoku_board.draw()
                                pygame.display.flip()
                                isSelected = sudoku_board.select(selected_row, selected_col - 1)
                                if isSelected:
                                    selected_row = selected_row
                                    selected_col = selected_col - 1
                                    sudoku_board.draw()
                                    pygame.display.flip()

                        elif event.key == pygame.K_RIGHT:
                            if selected_col < 9:
                                sudoku_board.deselect(selected_row, selected_col)
                                sudoku_board.draw()
                                pygame.display.flip()
                                isSelected = sudoku_board.select(selected_row, selected_col + 1)
                                if isSelected:
                                    selected_row = selected_row
                                    selected_col = selected_col + 1
                                    sudoku_board.draw()
                                    pygame.display.flip()





            # Clear screen
            screen.fill((173, 216, 230))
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

            elif screen_mode == "game":
                sudoku_board.draw()

                reset_rect = pygame.Rect(200, 755, 100, 40)
                restart_rect = pygame.Rect(350, 755, 100, 40)
                exit_rect = pygame.Rect(500, 755, 100, 40)
                reset_button = font.render("Reset", True, (0,0,0))
                restart_button = font.render("Restart", True, (0,0,0))
                exit_button = font.render("Exit", True, (0,0,0))
                reset_text = reset_button.get_rect(center=reset_rect.center)
                restart_text = restart_button.get_rect(center=restart_rect.center)
                exit_text = exit_button.get_rect(center=exit_rect.center)
                pygame.draw.rect(screen, default_color, reset_rect, border_radius=10)
                pygame.draw.rect(screen, default_color, restart_rect, border_radius=10)
                pygame.draw.rect(screen, default_color, exit_rect, border_radius=10)
                screen.blit(reset_button, reset_text)
                screen.blit(restart_button, restart_text)
                screen.blit(exit_button, exit_text)


            elif screen_mode == "win":
                screen.blit(winscreen_surface,winscreen_rect)

                exit_rect = pygame.Rect(300, 350, 200, 60)
                exit_button = font.render("Exit", True, (0,0,0))
                exit_text = exit_button.get_rect(center=exit_rect.center)
                pygame.draw.rect(screen, default_color, exit_rect, border_radius=10)
                screen.blit(exit_button, exit_text)

            elif screen_mode == "lose":
                screen.blit(losescreen_surface, losescreen_rect)

                restart_rect = pygame.Rect(350, 350, 200, 60)
                restart_button = font.render("Restart", True, (0,0,0))
                restart_text = restart_button.get_rect(center=restart_rect.center)
                pygame.draw.rect(screen, default_color, restart_rect, border_radius=10)
                screen.blit(restart_button, restart_text)


            pygame.display.flip()

    finally:
        pygame.quit()
if __name__ == "__main__":
    main()

