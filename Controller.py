import pygame


class game_controller:
    def __init__(self, player, running):
        self.player = player
        self.running = running
        
    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                else:
                    print("the button will be pressed", event.key)
                    self.player.set_direction(event.key)

        return self.running
