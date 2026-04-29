import pygame

def init_pygame(scr_size: tuple[int, int], font_size: int = 30):
    pygame.init() # Initialize Pygame package
    pygame.display.set_caption(f"Sliding puzzle") # Game Title
    screen = pygame.display.set_mode(scr_size) # Screen size
    font = pygame.font.Font(None, size=font_size)
    clock = pygame.time.Clock() # Create a Clock object to manage the screen update cycle
    return screen, font, clock

if __name__ == "__main__":
     width, height = 800, 100 # Screen size
     screen, font, clock = init_pygame((width, height), 15) # GUI initialization
     running = True # Event loop management variables

     while running: # Event loop
         
        for event in pygame.event.get(): # Event List
              if event.type == pygame.QUIT: # Window closing event
                   running = False
              screen.fill((255, 255, 255)) # Fill the screen with white
              center = width / 2, height / 2 # Center of the screen
              text_img = font.render(f"{event=}", True, (0, 0, 0)) # Text generation
              text_bbox = text_img.get_rect(center=center) # Location
              screen.blit(text_img, text_bbox) # Drawing text on the screen
        pygame.display.flip() # Screen Update
        clock.tick(60) # Set screen update cycle to 60 frames per second
     pygame.quit() # Pygame close