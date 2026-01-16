import pygame

class Player:
    def __init__(self, x, y, size, speed, color, border_color):
        self.rect = pygame.Rect(x, y, size, size)
        self.speed = speed
        self.color = color
        self.border_color = border_color
        self.vx = 0
        self.vy = 0
        self.started = False

    def set_direction(self, key):
        # if self.started:
        #     return
        if key == pygame.K_LEFT:
            self.vx = -self.speed
            self.vy = 0
            self.started = True
        elif key == pygame.K_RIGHT:
            self.vx = self.speed
            self.vy = 0
            self.started = True
        elif key == pygame.K_UP:
            self.vx = 0
            self.vy = -self.speed
            self.started = True
        elif key == pygame.K_DOWN:
            self.vx = 0
            self.vy = self.speed
            self.started = True

    def update(self, walls):
        self.rect.x += self.vx
        for wall in walls:
            if self.rect.colliderect(wall):
                if self.vx > 0:
                    self.rect.right = wall.left
                elif self.vx < 0:
                    self.rect.left = wall.right
                self.vx = -self.vx

        self.rect.y += self.vy
        for wall in walls:
            if self.rect.colliderect(wall):
                if self.vy > 0:
                    self.rect.bottom = wall.top
                elif self.vy < 0:
                    self.rect.top = wall.bottom
                self.vy = -self.vy

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)
        pygame.draw.rect(surface, self.border_color, self.rect, 2)


