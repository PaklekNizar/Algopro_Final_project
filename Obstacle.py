import pygame

class Obstacle:
    """
    Obstacle = a rectangular wall.
    - Collision uses self.rect (pygame.Rect)
    - Drawing uses fill + border
    """

    def __init__(
        self,
        x, y,
        width, height,
        fill_color=(230, 230, 230),
        border_color=(0, 0, 0),
        border_width=1
    ):
        self.rect = pygame.Rect(x, y, width, height)
        self.fill_color = fill_color
        self.border_color = border_color
        self.border_width = border_width

    def draw(self, surface):
        pygame.draw.rect(surface, self.fill_color, self.rect)
        if self.border_width > 0:
            pygame.draw.rect(surface, self.border_color, self.rect, self.border_width)


def make_border_walls(
    screen_w, screen_h,
    thickness=20,
    fill_color=(230, 230, 230),
    border_color=(0, 0, 0),
    border_width=1
):
    """
    Creates 4 border obstacles around the screen (top/bottom/left/right).
    Returns: list[Obstacle]
    """
    top    = Obstacle(0, 0, screen_w, thickness, fill_color, border_color, border_width)
    bottom = Obstacle(0, screen_h - thickness, screen_w, thickness, fill_color, border_color, border_width)
    left   = Obstacle(0, 0, thickness, screen_h, fill_color, border_color, border_width)
    right  = Obstacle(screen_w - thickness, 0, thickness, screen_h, fill_color, border_color, border_width)
    return [top, bottom, left, right]


def obstacles_to_rects(obstacles):
    """
    Converts list[Obstacle] -> list[pygame.Rect]
    This is what Player.update(walls) needs.
    """
    return [o.rect for o in obstacles]




