import pygame
class Cell:
    def __init__(self,value,row,col,screen):
        self.value = value
        self.row = row
        self.col = col
        self.screen = screen
        self.sketched_value = 0
        if value != 0:
            self.isSketched = False
        else:
            self.isSketched = True
        self.selected = False

    def set_cell_value(self,value):
        self.value = value

    def set_sketched_value(self,value):
        self.value = value
        self.isSketched = True

    def draw(self, width, height, selected= False):
        x_pos1 = (self.col - 1) * width
        y_pos1 = (self.row - 1) * height
        x_pos2 = self.col * width
        y_pos2 = self.row * height

        right_line_bold = 1
        left_line_bold = 1
        top_line_bold = 1
        bottom_line_bold = 1
        color = (255,255,255)
        if self.col == 3 or self.col == 6 or self.col == 9:
            right_line_bold= 5
        if self.col == 1:
            left_line_bold= 5
        if self.row == 3 or self.row == 6 or self.row == 9:
            bottom_line_bold= 5
        if self.row == 1:
            top_line_bold= 5
        if selected:
            color= (255,0,0)
            right_line_bold = 5
            left_line_bold = 5
            top_line_bold = 5
            bottom_line_bold = 5
            self.selected = selected

        #top
        pygame.draw.line(self.screen, color, (x_pos1, y_pos1), (x_pos2, y_pos1), top_line_bold)

        #bottom
        pygame.draw.line(self.screen, color, (x_pos1, y_pos2), (x_pos2, y_pos2), bottom_line_bold)

        #left
        pygame.draw.line(self.screen, color, (x_pos1, y_pos1), (x_pos1, y_pos2), left_line_bold)

        #right
        pygame.draw.line(self.screen, color, (x_pos2, y_pos1), (x_pos2, y_pos2), right_line_bold)

        font = pygame.font.SysFont("Arial", 28)
        if self.value != 0:
            if not self.isSketched:
                color = (255,255,255)
            elif self.isSketched:
                color = (50, 50, 50)
            text = font.render(str(self.value), True, color)
            center_x = x_pos1 + width/2
            center_y = y_pos1 + height/2
            text_rect = text.get_rect(center=(center_x, center_y))
            self.screen.blit(text, text_rect)


