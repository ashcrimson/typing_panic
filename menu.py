import pygame
import math


from settings import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    BLACK,
    WHITE,
    PINK,
    CYAN,
    GRAY
)


class Menu:

    def __init__(self, screen):

        self.screen = screen

        self.title_font = pygame.font.SysFont(
            "arial", 76, bold=True
        )

        self.subtitle_font = pygame.font.SysFont(
            "arial", 22
        )

        self.button_font = pygame.font.SysFont(
            "arial", 32, bold=True
        )

        self.info_font = pygame.font.SysFont(
            "arial", 18
        )

        self.options = [
            "START GAME",
            "QUIT GAME"
        ]

        self.selected = 0

        self.buttons = []

        self.animation_time = 0

        # Crear posiciones de los botones
        for i, option in enumerate(self.options):

            rect = pygame.Rect(
                SCREEN_WIDTH // 2 - 160,
                340 + i * 85,
                320,
                60
            )

            self.buttons.append(rect)

    # ======================================
    # EVENTOS
    # ======================================

    def handle_event(self, event):

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP:

                self.selected = (
                    self.selected - 1
                ) % len(self.options)

            elif event.key == pygame.K_DOWN:

                self.selected = (
                    self.selected + 1
                ) % len(self.options)

            elif event.key in (
                pygame.K_RETURN,
                pygame.K_SPACE
            ):

                return self.select_option()

            elif event.key == pygame.K_ESCAPE:

                return "quit"

        if event.type == pygame.MOUSEMOTION:

            for i, rect in enumerate(self.buttons):

                if rect.collidepoint(event.pos):
                    self.selected = i

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                for i, rect in enumerate(self.buttons):

                    if rect.collidepoint(event.pos):

                        self.selected = i

                        return self.select_option()

        return None

    # ======================================
    # SELECCIONAR OPCION
    # ======================================

    def select_option(self):

        if self.selected == 0:
            return "start"

        elif self.selected == 1:
            return "quit"

        return None

    # ======================================
    # FONDO ANIMADO
    # ======================================

    def draw_background(self):

        self.screen.fill(BLACK)

        # Cuadricula animada
        grid_size = 50

        offset = int(self.animation_time * 20) % grid_size

        for x in range(0, SCREEN_WIDTH, grid_size):

            pygame.draw.line(
                self.screen,
                (28, 20, 42),
                (x, 0),
                (x, SCREEN_HEIGHT)
            )

        for y in range(-grid_size, SCREEN_HEIGHT, grid_size):

            pygame.draw.line(
                self.screen,
                (28, 20, 42),
                (0, y + offset),
                (SCREEN_WIDTH, y + offset)
            )

        # Linea de luz decorativa
        pulse = abs(
            math.sin(self.animation_time * 2)
        )

        line_color = (
            int(100 + pulse * 100),
            30,
            int(150 + pulse * 80)
        )

        pygame.draw.line(
            self.screen,
            line_color,
            (100, 260),
            (800, 260),
            2
        )

    # ======================================
    # TITULO
    # ======================================

    def draw_title(self):

        pulse = abs(
            math.sin(self.animation_time * 3)
        )

        title_color = (
            255,
            int(80 + pulse * 60),
            int(160 + pulse * 80)
        )

        title = self.title_font.render(
            "TYPING PANIC!",
            True,
            title_color
        )

        title_rect = title.get_rect(
            center=(SCREEN_WIDTH // 2, 140)
        )

        self.screen.blit(title, title_rect)

        subtitle = self.subtitle_font.render(
            "THE ULTIMATE KEYBOARD CHALLENGE",
            True,
            CYAN
        )

        subtitle_rect = subtitle.get_rect(
            center=(SCREEN_WIDTH // 2, 205)
        )

        self.screen.blit(subtitle, subtitle_rect)

    # ======================================
    # BOTONES
    # ======================================

    def draw_buttons(self):

        for i, rect in enumerate(self.buttons):

            selected = (i == self.selected)

            if selected:

                background_color = (65, 25, 65)
                border_color = PINK
                text_color = WHITE

            else:

                background_color = (25, 25, 40)
                border_color = CYAN
                text_color = GRAY

            pygame.draw.rect(
                self.screen,
                background_color,
                rect,
                border_radius=8
            )

            pygame.draw.rect(
                self.screen,
                border_color,
                rect,
                width=2,
                border_radius=8
            )

            text = self.button_font.render(
                self.options[i],
                True,
                text_color
            )

            text_rect = text.get_rect(
                center=rect.center
            )

            self.screen.blit(text, text_rect)

    # ======================================
    # INFORMACION
    # ======================================

    def draw_info(self):

        text = self.info_font.render(
            "USE ARROW KEYS OR MOUSE TO NAVIGATE",
            True,
            GRAY
        )

        rect = text.get_rect(
            center=(SCREEN_WIDTH // 2, 550)
        )

        self.screen.blit(text, rect)

    # ======================================
    # ACTUALIZAR
    # ======================================

    def update(self, dt):

        self.animation_time += dt

    # ======================================
    # DIBUJAR MENU
    # ======================================

    def draw(self):

        self.draw_background()

        self.draw_title()

        self.draw_buttons()

        self.draw_info()