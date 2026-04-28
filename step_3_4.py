import pygame
import sys

# Өмнөх алхмуудаас импортлох
try:
    from step_1_2 import init_board
    from step_2_1 import move_zero_to
    from step_2_2 import is_board_solved, shuffle_board
    from step_3_2 import get_screen_size, init_pygame
except ImportError as e:
    print(f"Алдаа: Файл дутуу байна! {e}")
    sys.exit()

def draw_transparent_board(board, screen, font):
    n_rows = len(board)
    n_cols = len(board[0])
    cell_w = screen.get_width() // n_cols
    cell_h = screen.get_height() // n_rows

    # ТОД ЦЭНХЭР ӨНГӨ (Neon Blue)
    NEON_BLUE = (0, 191, 255) 
    WHITE_TRANS = (255, 255, 255)

    for r in range(n_rows):
        for c in range(n_cols):
            value = board[r][c]
            if value != 0:
                rect = pygame.Rect(c * cell_w, r * cell_h, cell_w, cell_h)
                
                # 1. ТУНГАЛАГ ДЭВСРЭГ (Тоог илүү тод харагдуулна)
                inner_rect = rect.inflate(-6, -6) 
                overlay = pygame.Surface((inner_rect.width, inner_rect.height))
                overlay.set_alpha(100) # 0-255 (Бага байх тусам илүү нэвт харагдана)
                overlay.fill((0, 0, 0)) # Хар тунгалаг дэвсгэр цэнхэр тоог илүү тодруулдаг
                screen.blit(overlay, inner_rect.topleft)

                # 2. НҮДНИЙ ХҮРЭЭ (Цэнхэр)
                pygame.draw.rect(screen, NEON_BLUE, rect, 2)
                
                # 3. ТОНУУДЫГ ТОД ЦЭНХЭР ӨНГӨӨР
                text_surf = font.render(str(value), True, NEON_BLUE)
                text_rect = text_surf.get_rect(center=rect.center)
                screen.blit(text_surf, text_rect)

if __name__ == "__main__":
    n_rows, n_cols = 4, 8
    board = init_board(n_rows, n_cols)
    shuffle_board(board, seed=1)
    
    scr_size = get_screen_size(n_rows, n_cols)
    screen, font, clock = init_pygame(scr_size)
    
    # Фонтыг илүү тод болгох
    font.set_bold(True)


    try:
        background_img = pygame.image.load("img/car-mercedes.jpg")
        background_img = pygame.transform.scale(background_img, scr_size)
    except:
        background_img = None

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                key_map = {pygame.K_UP: "up", pygame.K_DOWN: "down", 
                           pygame.K_LEFT: "left", pygame.K_RIGHT: "right"}
                if event.key in key_map:
                    move_zero_to(board, key_map[event.key])
                    if is_board_solved(board):
                        running = False

        if background_img:
            screen.blit(background_img, (0, 0))
        else:
            screen.fill((20, 20, 20))

        draw_transparent_board(board, screen, font)
        
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()