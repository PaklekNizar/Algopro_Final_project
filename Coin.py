import pygame


class Coin:
    def __init__(
        self,
        x,
        y,
        radius=16,
        value=1,
        fill_color=(255, 215, 0),
        outline_color=(0, 0, 0),
        outline_width=3,
    ):
        self.x = x
        self.y = y
        self.radius = radius
        self.value = value

        self.fill_color = fill_color
        self.outline_color = outline_color
        self.outline_width = outline_width

        self.collected = False
        self.rect = pygame.Rect(
            self.x - self.radius,
            self.y - self.radius,
            self.radius * 2,
            self.radius * 2,
        )

    def reset(self):
        self.collected = False

    def collect_if_hit(self, player_rect):
        if self.collected:
            return False

        if player_rect.colliderect(self.rect):
            self.collected = True
            return True

        return False

    def draw(self, surface):
        if self.collected:
            return

        pygame.draw.circle(surface, self.fill_color, (self.x, self.y), self.radius)
        if self.outline_width > 0:
            pygame.draw.circle(
                surface,
                self.outline_color,
                (self.x, self.y),
                self.radius,
                self.outline_width,
            )
