import pygame
import sys

from Character import Player
from Controller import game_controller

SCREEN_WIDTH  = 960
SCREEN_HEIGHT = 720
FPS = 60

PLAYER_SIZE  = 40
LEVEL = 1
PLAYER_SPEED = [5, 5, 8, 9, 10]
COLOR_BG     = (240, 240, 240) 
COLOR_WALL   = (230, 230, 230)
COLOR_PLAYER = (0, 200, 0)
COLOR_BORDER = (0, 0, 0)


def create_walls():
    walls = []

    # --- outer border (used by all levels) ---
    border_top    = pygame.Rect(0, 0, SCREEN_WIDTH, 20)
    border_bottom = pygame.Rect(0, SCREEN_HEIGHT - 20, SCREEN_WIDTH, 20)
    border_left   = pygame.Rect(0, 0, 20, SCREEN_HEIGHT)
    border_right  = pygame.Rect(SCREEN_WIDTH - 20, 0, 20, SCREEN_HEIGHT)
    walls.extend([border_top, border_bottom, border_left, border_right])

    if LEVEL == 0:
        # simple two–bar layout (your current map)
        wall_middle_top    = pygame.Rect(150, 200, SCREEN_WIDTH - 300, 30)
        wall_middle_bottom = pygame.Rect(150, 500, SCREEN_WIDTH - 300, 30)
        walls.extend([wall_middle_top, wall_middle_bottom])

    elif LEVEL == 1:
        # --- Level 1: more complex zig-zag map ---

        # row 1 – high platforms with a gap in the middle
        wall1_left  = pygame.Rect(80, 150, 260, 30)
        wall1_right = pygame.Rect(620, 150, 260, 30)

        # row 2 – staggered middle platforms
        wall2_left  = pygame.Rect(40, 320, 220, 30)
        wall2_mid   = pygame.Rect(360, 320, 240, 30)
        wall2_right = pygame.Rect(700, 320, 220, 30)

        # row 3 – lower platforms with another center gap
        wall3_left  = pygame.Rect(80, 490, 260, 30)
        wall3_right = pygame.Rect(620, 490, 260, 30)

        # vertical walls to force path changes
        vwall1 = pygame.Rect(300, 180, 30, 310)   # left vertical pillar
        vwall2 = pygame.Rect(630, 210, 30, 280)   # right vertical pillar

        walls.extend([
            wall1_left, wall1_right,
            wall2_left, wall2_mid, wall2_right,
            wall3_left, wall3_right,
            vwall1, vwall2
        ])

    return walls



def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("RangeBlock - Player Test")
    clock = pygame.time.Clock()

    start_x = SCREEN_WIDTH // 2 - PLAYER_SIZE // 2
    start_y = SCREEN_HEIGHT // 2 - PLAYER_SIZE // 2
    player = Player(start_x, start_y, PLAYER_SIZE, PLAYER_SPEED[LEVEL],
                    COLOR_PLAYER, COLOR_BORDER)
    walls = create_walls()

    running = True
    controller = game_controller(player, running)
    while running:
        clock.tick(FPS)

        running = controller.handle_input()
        player.update(walls)

        screen.fill(COLOR_BG)
        for w in walls:
            pygame.draw.rect(screen, COLOR_WALL, w)
            pygame.draw.rect(screen, COLOR_BORDER, w, 1)
        player.draw(screen)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()


