
import pygame
import os


class Character:

    def __init__(self):

        self.image_path = os.path.join(
            os.path.dirname(__file__),
            "assets",
            "images",
            "kangel_spritesheets"
        )

        self.animations = {}

        self.animation_speed = 125
        self.animation_timer = 0
        self.frame_index = 0

        self.current_animation = None
        self.animation_finished = False

        self.rect = pygame.Rect(0, 0, 250, 150)
        self.rect.center = (770, 455)

        self.load_animation("idle")
        self.set_emotion("idle")

    def load_animation(self, name):

        if name in self.animations:
            return

        frames = []

        for i in range(1, 5):

            path = os.path.join(
                self.image_path,
                f"{name}_{i}.png"
            )

            image = pygame.image.load(
                path
            ).convert_alpha()

            image = pygame.transform.smoothscale(
                image,
                (250, 150)
            )

            frames.append(image)

        self.animations[name] = frames

    def set_emotion(self, name):

        if name == self.current_animation:
            return

        self.load_animation(name)

        self.current_animation = name
        self.frame_index = 0
        self.animation_timer = 0
        self.animation_finished = False

        self.image = self.animations[name][0]

    def update(self, dt):

        if self.animation_finished:
            return

        self.animation_timer += dt * 1000

        while self.animation_timer >= self.animation_speed:

            self.animation_timer -= self.animation_speed

            frames = self.animations[
                self.current_animation
            ]

            if self.frame_index < len(frames) - 1:

                self.frame_index += 1

                self.image = frames[
                    self.frame_index
                ]

            else:

                if self.current_animation == "idle":
                    self.frame_index = 0
                    self.image = frames[0]

                elif self.current_animation == "game_over":
                    self.animation_finished = True

                else:
                    self.set_emotion("idle")
                    break

    def draw(self, surface):

        surface.blit(
            self.image,
            self.rect
        )
