import sys
import pygame
from sudoku_generator import Board

def draw_button(screen, text, rect, img, font):
    if img:
        scaled_img = pygame.transform.scale(img, (rect.width, rect.height))
        screen.blit(scaled_img, rect.topleft)
    else:
        pygame.draw.rect(screen, (200, 120, 40), rect, border_radius=6)
        pygame.draw.rect(screen, (0, 0, 0), rect, 2, border_radius=6)
    label = font.render(text, True, (255, 255, 255))
    screen.blit(label, label.get_rect(center=rect.center))

def start_screen(screen, bg_img, button_img, title_font, sub_font, button_font):
    if bg_img:
        screen.blit(bg_img, (0, 0))
    else:
        screen.fill((255, 255, 255))
    title_text = title_font.render("Welcome to Sudoku", True, (255, 255, 255))
    subtitle_text = sub_font.render("Select Game Mode", True, (255, 255, 255))
    screen.blit(title_text, title_text.get_rect(center=(270, 150)))
    screen.blit(subtitle_text, subtitle_text.get_rect(center=(270, 260)))
    easy_button = pygame.Rect(60, 330, 120, 50)
    medium_button = pygame.Rect(210, 330, 120, 50)
    hard_button = pygame.Rect(360, 330, 120, 50)
    draw_button(screen, "Easy", easy_button, button_img, button_font)
    draw_button(screen, "Medium", medium_button, button_img, button_font)
    draw_button(screen, "Hard", hard_button, button_img, button_font)
    return easy_button, medium_button, hard_button

def main():
    pygame.init()
    screen = pygame.display.set_mode((540, 620))
    pygame.display.set_caption("Sudoku")

    try:
        title_font = pygame.font.Font("PressStart2P.ttf", 25)
        sub_font = pygame.font.Font("PressStart2P.ttf", 25)
        button_font = pygame.font.Font("PressStart2P.ttf", 17)
    except pygame.error:
        title_font = pygame.font.Font(None, 36)
        sub_font = pygame.font.Font(None, 36)
        button_font = pygame.font.Font(None, 25)

    try:
        bg_img = pygame.image.load("background.png").convert()
        bg_img = pygame.transform.scale(bg_img, (540, 620))
    except pygame.error:
        bg_img = None
    
    try:
        button_img = pygame.image.load("button.png").convert_alpha()
    except pygame.error:
        button_img = None
    
    state = "START"
    board = None

    reset_button = pygame.Rect(200, 550, 140, 50)
    restart_button = pygame.Rect(380, 550, 140, 50)
    exit_button = pygame.Rect(20, 550, 140, 50)

    while True:
        if state == "START":
            easy_button, medium_button, hard_button = start_screen(screen, bg_img, button_img, title_font, sub_font, button_font)
        elif state == "PLAYING":
            if bg_img:
                screen.blit(bg_img, (0, 0))
            else:
                screen.fill((255, 255, 255))
            
            board.draw()
            draw_button(screen, "Reset", reset_button, button_img, button_font)
            draw_button(screen, "Restart", restart_button, button_img, button_font)
            draw_button(screen, "Exit", exit_button, button_img, button_font)
        elif state in ("WON", "LOST"):
            if bg_img:
                screen.blit(bg_img, (0, 0))
            else:
                screen.fill((255, 255, 255))
            result_text = title_font.render("Game Won!" if state == "WON" else "Game Over :(", True, (255, 255, 255) if bg_img else (0, 0, 0))
            screen.blit(result_text, result_text.get_rect(center=(270, 150)))
            end_button = pygame.Rect(200, 300, 140, 50)
            draw_button(screen, "Exit" if state == "WON" else "Restart", end_button, button_img, button_font)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if state == "START" and event.type == pygame.MOUSEBUTTONDOWN:
                if easy_button.collidepoint(event.pos):
                    board = Board(540, 620, screen, "easy")
                    state = "PLAYING"
                elif medium_button.collidepoint(event.pos):
                    board = Board(540, 620, screen, "medium")
                    state = "PLAYING"
                elif hard_button.collidepoint(event.pos):
                    board = Board(540, 620, screen, "hard")
                    state = "PLAYING"
            elif state == "PLAYING":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if board.click(*event.pos):
                        board.select(*board.click(*event.pos))
                    elif reset_button.collidepoint(event.pos):
                        board.reset_to_original()
                    elif restart_button.collidepoint(event.pos):
                        state = "START"
                    elif exit_button.collidepoint(event.pos):
                        pygame.quit()
                        sys.exit()
                elif event.type == pygame.KEYDOWN and board.selected:
                    r, c = board.selected
                    if event.key == pygame.K_UP and r > 0:
                        board.select(r - 1, c)
                    elif event.key == pygame.K_DOWN and r < 8:
                        board.select(r + 1, c)
                    elif event.key == pygame.K_LEFT and c > 0:
                        board.select(r, c - 1)
                    elif event.key == pygame.K_RIGHT and c < 8:
                        board.select(r, c + 1)
                    elif pygame.K_1 <= event.key <= pygame.K_9:
                        board.sketch(event.key - pygame.K_0)
                    elif event.key == pygame.K_BACKSPACE or event.key == pygame.K_DELETE:
                        board.clear()
                    elif event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
                        cell = board.cells[r][c]
                        if cell.sketched_value != 0:
                            board.place_number(cell.sketched_value)
                            if board.is_full():
                                state = "WON" if board.check_board() else "LOST"
            elif state in ("WON", "LOST") and event.type == pygame.MOUSEBUTTONDOWN:
                if end_button.collidepoint(event.pos):
                    if state == "WON":
                        pygame.quit()
                        sys.exit()
                    else:
                        state = "START"
        pygame.display.flip()
    
if __name__ == "__main__":
    main()

    

