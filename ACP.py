import pygame

def initialize_game(width, height, caption):
    pygame.init()
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption(caption)
    return screen

def draw_elements(screen, colors):
    WHITE, RED, GREEN = colors
    
    screen.fill(WHITE)

    pygame.draw.rect(screen, RED, (50, 50, 200, 100))

    text_font = pygame.font.Font(None, 36)
    text_content = "Hello, Pygame!"
    text_surface = text_font.render(text_content, True, GREEN)
    text_position = text_surface.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2))
    screen.blit(text_surface, text_position)

    pygame.display.flip()

def main():
    SCREEN_WIDTH = 800
    SCREEN_HEIGHT = 600
    WHITE = (255, 255, 255)
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)
    colors = (WHITE, RED, GREEN)

    screen = initialize_game(SCREEN_WIDTH, SCREEN_HEIGHT, "Pygame Elements with Functions")

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        draw_elements(screen, colors)

    pygame.quit()

if __name__ == "__main__":
    main()