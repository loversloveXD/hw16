import sys
import pygame

# hw2.py -- create a simple Pygame window (first game screen)

WIDTH, HEIGHT = 800, 600
FPS = 60
BG_COLOR = (30, 30, 40)
ACCENT_COLOR = (200, 120, 40)

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("My First Pygame Screen")
    clock = pygame.time.Clock()

    # Simple font to show instructions
    font = pygame.font.SysFont(None, 28)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            # Allow quitting with Escape
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        # --- Update (placeholder) ---
        # (Game state updates would go here)

        # --- Draw ---
        screen.fill(BG_COLOR)

        # Draw a centered "player" rectangle
        player_rect = pygame.Rect(0, 0, 80, 80)
        player_rect.center = (WIDTH // 2, HEIGHT // 2)
        pygame.draw.rect(screen, ACCENT_COLOR, player_rect, border_radius=8)

        # Draw title and instructions
        title_surf = font.render("First Pygame Screen", True, (230, 230, 230))
        instr_surf = font.render("Close window or press ESC to quit", True, (180, 180, 180))
        screen.blit(title_surf, (20, 20))
        screen.blit(instr_surf, (20, 50))

        # Show FPS in the window caption (optional)
        fps = int(clock.get_fps())
        pygame.display.set_caption(f"My First Pygame Screen - FPS: {fps}")

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()