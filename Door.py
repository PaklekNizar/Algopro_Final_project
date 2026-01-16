import pygame


class Door:
    def __init__(
        self,
        x,
        y,
        width=40,
        height=90,
        locked=True,
        solid_when_locked=True,
        locked_color=(150, 90, 40),
        unlocked_color=(0, 200, 0),
        outline_color=(0, 0, 0),
        outline_width=3,
    ):
        self.rect = pygame.Rect(x, y, width, height)

        self.locked = locked
        self.solid_when_locked = solid_when_locked

        self.locked_color = locked_color
        self.unlocked_color = unlocked_color
        self.outline_color = outline_color
        self.outline_width = outline_width

    def unlock(self):
        self.locked = False

    def lock(self):
        self.locked = True

    def is_unlocked(self):
        return not self.locked

    def should_block_player(self):
        return self.locked and self.solid_when_locked

    def can_enter(self, player_rect):
        return (not self.locked) and player_rect.colliderect(self.rect)

    def draw(self, surface):
        color = self.locked_color if self.locked else self.unlocked_color
        pygame.draw.rect(surface, color, self.rect)
        if self.outline_width > 0:
            pygame.draw.rect(surface, self.outline_color, self.rect, self.outline_width)
