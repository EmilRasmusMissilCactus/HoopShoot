import pygame
pygame.init()

WIDHT, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDHT, HEIGHT))
pygame.display.set_caption("Menu")
fps = 60
timer = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 30)
main_menu = True


class Button:
    def __init__(self, txt, pos):
        self.pos = pos
        self.button = pygame.rect.Rect((self.pos[0], self.pos[1]), (250, 50))
        self.text = txt

    def draw(self, surface):
        pygame.draw.rect(surface, "dark grey", self.button, 0, 5)
        text = font.render(self.text, True, "white")
        surface.blit(text, (self.pos[0] + 10, self.pos[1] + 10))

    def check_click(self):
        if self.button.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            return True
        return False
    
    

def draw_menu():
    command = 0
    play_button = Button("Play", (300, 200))
    change_difficulty_button = Button("Change difficulty", (300, 260))
    change_background_button = Button("Change background", (300, 320))
    play_button.draw(screen) 
    change_difficulty_button.draw(screen)
    change_background_button.draw(screen)
    if play_button.check_click():
        command = 1
    if change_difficulty_button.check_click():
        command = 2
    if change_background_button.check_click():
        command = 3
    return command



def draw_game():
    button = Button("Menu", (500, 600))
    button.draw(screen)
    return button.check_click()



run = True
while run:
    screen.fill("white")
    timer.tick(fps)
    if main_menu:
        draw_menu()
    else:
        draw_game()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    pygame.display.flip()
pygame.quit()
