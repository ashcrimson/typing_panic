
import pygame
import random
import math
import os

from settings import *
from audio import Audio
from particles import Particle
from word_manager import WordManager
from menu import Menu
from character import Character


class Game:

    def __init__(self):

        self.screen = pygame.display.set_mode(
            (SCREEN_WIDTH, SCREEN_HEIGHT)
        )

        pygame.display.set_caption("TYPING PANIC!")

        # Menu principal
        self.menu = Menu(self.screen)
        self.game_state = "menu"

        self.canvas = pygame.Surface(
            (SCREEN_WIDTH, SCREEN_HEIGHT)
        )

        # Fondo de la habitacion
        room_path = os.path.join(
            os.path.dirname(__file__),
            "assets",
            "images",
            "room.png"
        )

        self.background = pygame.image.load(
            room_path
        ).convert()

        self.background = pygame.transform.smoothscale(
            self.background,
            (SCREEN_WIDTH, SCREEN_HEIGHT)
        )

        self.clock = pygame.time.Clock()

        # Fuentes
        self.font_title = pygame.font.SysFont(
            "arial", 48, bold=True
        )

        self.font_word = pygame.font.SysFont(
            "arial", 64, bold=True
        )

        self.font_info = pygame.font.SysFont(
            "arial", 24
        )

        self.font_game_over = pygame.font.SysFont(
            "arial", 72, bold=True
        )

        self.font_effect = pygame.font.SysFont(
            "arial", 36, bold=True
        )

        # Sistemas
        self.audio = Audio()
        self.word_manager = WordManager()
        self.character = Character()

        # Estado
        self.score = 0
        self.completed_words = 0
        self.lives = MAX_LIVES
        self.combo = 0

        self.game_over = False
        self.running = True

        # Efectos
        self.particles = []

        self.flash_timer = 0
        self.flash_color = GREEN

        self.shake_timer = 0
        self.shake_duration = 300

    # ======================================
    # COMPLETAR PALABRA
    # ======================================

    def complete_word(self):

        self.completed_words += 1
        self.combo += 1

        bonus = min((self.combo - 1) * 10, 100)

        self.score += 100 + bonus

        self.flash_color = GREEN
        self.flash_timer = 180

        self.audio.play("correct")
        self.character.set_emotion("happy")

        for i in range(30):

            self.particles.append(
                Particle(
                    SCREEN_WIDTH // 2,
                    330
                )
            )

        self.word_manager.new_word(
            self.completed_words
        )

    # ======================================
    # PERDER VIDA
    # ======================================

    def lose_life(self):

        self.lives -= 1
        self.combo = 0

        self.flash_color = RED
        self.flash_timer = 250

        self.shake_timer = self.shake_duration

        self.audio.play("damage")

        if self.lives <= 0:
            self.character.set_emotion("game_over")
        else:
            self.character.set_emotion("damage")

        if self.lives <= 0:

            self.game_over = True

            self.audio.play("gameover")

        else:

            self.word_manager.new_word(
                self.completed_words
            )

    # ======================================
    # REINICIAR
    # ======================================

    def restart_game(self):

        self.score = 0
        self.completed_words = 0
        self.lives = MAX_LIVES
        self.combo = 0

        self.game_over = False

        self.particles.clear()

        self.flash_timer = 0
        self.shake_timer = 0

        self.word_manager.new_word(0)
        self.character.set_emotion("idle")

    # ======================================
    # EVENTOS
    # ======================================

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

            # MENU PRINCIPAL
            if self.game_state == "menu":

                action = self.menu.handle_event(event)

                if action == "start":

                    self.restart_game()

                    self.audio.play_music("music.ogg")

                    self.game_state = "playing"

                elif action == "quit":

                    self.running = False

                continue

            # JUEGO
            if event.type == pygame.KEYDOWN:

                if self.game_over:

                    if event.key == pygame.K_RETURN:
                        self.restart_game()

                else:

                    if event.key == pygame.K_BACKSPACE:

                        self.word_manager.player_input = (
                            self.word_manager.player_input[:-1]
                        )


                    elif event.unicode.isalnum():

                        if len(self.word_manager.player_input) < len(
                                self.word_manager.current_word
                        ):

                            self.audio.play("key")
                            self.character.set_emotion("typing")

                            self.word_manager.player_input += (
                                event.unicode.upper()
                            )

                            if (
                                    self.word_manager.player_input
                                    == self.word_manager.current_word
                            ):
                                self.complete_word()

    # ======================================
    # ACTUALIZAR JUEGO
    # ======================================

    def update(self, dt):
        self.character.update(dt)
        if not self.game_over:

            elapsed = (
                pygame.time.get_ticks()
                - self.word_manager.word_start_time
            )

            word_time = self.word_manager.get_word_time(
                self.completed_words
            )

            remaining = word_time - elapsed

            if remaining <= word_time * 0.25:

                if not self.word_manager.warning_played:

                    self.audio.play("warning")

                    self.word_manager.warning_played = True

            if elapsed >= word_time:

                self.lose_life()

        self.update_effects(dt)

    # ======================================
    # ACTUALIZAR EFECTOS
    # ======================================

    def update_effects(self, dt):

        for particle in self.particles:
            particle.update(dt)

        self.particles = [
            particle for particle in self.particles
            if particle.life > 0
        ]

        if self.flash_timer > 0:

            self.flash_timer = max(
                0,
                self.flash_timer - dt * 1000
            )

        if self.shake_timer > 0:

            self.shake_timer = max(
                0,
                self.shake_timer - dt * 1000
            )

    # ======================================
    # DIBUJAR PANELES TRANSLUCIDOS
    # ======================================

    def draw_panel(self, rect, alpha=185):

        panel = pygame.Surface(
            (rect.width, rect.height),
            pygame.SRCALPHA
        )

        pygame.draw.rect(
            panel,
            (35, 12, 48, alpha),
            panel.get_rect(),
            border_radius=10
        )

        pygame.draw.rect(
            panel,
            (255, 100, 195, 210),
            panel.get_rect(),
            width=2,
            border_radius=10
        )

        self.canvas.blit(panel, rect.topleft)

    # ======================================
    # DIBUJAR TEXTO
    # ======================================

    def draw_text(self, text, font, color, x, y):

        surface = font.render(text, True, color)

        rect = surface.get_rect(center=(x, y))

        self.canvas.blit(surface, rect)

    # ======================================
    # DIBUJAR PALABRA
    # ======================================

    def draw_word_progress(self):

        word = self.word_manager.current_word
        player_input = self.word_manager.player_input

        x = SCREEN_WIDTH // 2
        y = 300

        total_width = self.font_word.size(word)[0]

        # Panel detras de la palabra
        panel_rect = pygame.Rect(
            x - total_width // 2 - 25,
            y - 15,
            total_width + 50,
            self.font_word.get_height() + 30
        )

        self.draw_panel(panel_rect, 205)

        start_x = x - total_width // 2

        current_x = start_x

        for i, letter in enumerate(word):

            color = WHITE

            if i < len(player_input):
                color = GREEN

            surface = self.font_word.render(
                letter, True, color
            )

            self.canvas.blit(
                surface,
                (current_x, y)
            )

            current_x += surface.get_width()

    # ======================================
    # DIBUJAR INPUT
    # ======================================

    def draw_input(self):

        word = self.word_manager.current_word
        player_input = self.word_manager.player_input

        # Panel de entrada
        self.draw_panel(
            pygame.Rect(
                SCREEN_WIDTH // 2 - 180,
                380,
                360,
                55
            ),
            190
        )

        color = GREEN

        if not word.startswith(player_input):
            color = RED

        self.draw_text(
            player_input,
            self.font_info,
            color,
            SCREEN_WIDTH // 2,
            400
        )

    # ======================================
    # DIBUJAR TEMPORIZADOR
    # ======================================

    def draw_timer(self):

        # Panel del temporizador
        self.draw_panel(
            pygame.Rect(220, 440, 440, 100),
            190
        )

        word_time = self.word_manager.get_word_time(
            self.completed_words
        )

        elapsed = (
            pygame.time.get_ticks()
            - self.word_manager.word_start_time
        )

        remaining = max(0, word_time - elapsed)

        percentage = remaining / word_time

        pygame.draw.rect(
            self.canvas,
            DARK_GRAY,
            (250, 460, 400, 18),
            border_radius=9
        )

        bar_color = GREEN

        if percentage < 0.5:
            bar_color = PINK

        if percentage < 0.25:
            bar_color = RED

        pygame.draw.rect(
            self.canvas,
            bar_color,
            (250, 460, int(400 * percentage), 18),
            border_radius=9
        )

        self.draw_text(
            f"TIME: {remaining / 1000:.1f}",
            self.font_info,
            WHITE,
            SCREEN_WIDTH // 2,
            510
        )

    # ======================================
    # DIBUJAR VIDAS
    # ======================================

    def draw_lives(self):

        center_x = 500
        y = 155

        heart_width = 28
        spacing = 38

        start_x = center_x - ((self.lives - 1) * spacing) // 2

        for i in range(self.lives):
            x = start_x + i * spacing

            # Parte superior del corazón
            pygame.draw.circle(
                self.canvas, RED, (x - 6, y - 3), 8
            )

            pygame.draw.circle(
                self.canvas, RED, (x + 6, y - 3), 8
            )

            # Punta inferior
            pygame.draw.polygon(
                self.canvas,
                RED,
                [
                    (x - 13, y),
                    (x + 13, y),
                    (x, y + 16)
                ]
            )
    # ======================================
    # GAME OVER
    # ======================================

    def draw_game_over(self):

        # Panel del resultado final
        self.draw_panel(
            pygame.Rect(180, 235, 440, 180),
            205
        )

        self.draw_text(
            "FINAL SCORE",
            self.font_info,
            WHITE,
            SCREEN_WIDTH // 2,
            315
        )

        self.draw_text(
            str(self.score),
            self.font_effect,
            YELLOW,
            SCREEN_WIDTH // 2,
            355
        )

        self.draw_text(
            f"WORDS COMPLETED: {self.completed_words}",
            self.font_info,
            CYAN,
            SCREEN_WIDTH // 2,
            395
        )

        self.draw_text(
            "PRESS ENTER TO RESTART",
            self.font_info,
            WHITE,
            SCREEN_WIDTH // 2,
            435
        )

    # ======================================
    # DIBUJAR EFECTOS
    # ======================================

    def draw_effects(self):

        for particle in self.particles:
            particle.draw(self.canvas)

        if self.flash_timer > 0:

            alpha = int(
                90 * self.flash_timer / 250
            )

            flash_surface = pygame.Surface(
                (SCREEN_WIDTH, SCREEN_HEIGHT),
                pygame.SRCALPHA
            )

            flash_surface.fill(
                (*self.flash_color, alpha)
            )

            self.canvas.blit(
                flash_surface,
                (0, 0)
            )

    # ======================================
    # DIBUJAR TODO
    # ======================================

    def draw(self):

        # Fondo de la habitacion
        self.canvas.blit(self.background, (0, 0))

        # KAngel
        self.character.draw(self.canvas)

        pulse = abs(
            math.sin(pygame.time.get_ticks() * 0.003)
        )

        title_color = (
            255,
            int(80 + pulse * 60),
            int(160 + pulse * 80)
        )

        self.draw_text(
            "TYPING PANIC!",
            self.font_title,
            title_color,
            SCREEN_WIDTH // 2,
            80
        )

        # Estadisticas con paneles
        self.draw_text_panel_placeholder = None

        self.draw_panel(
            pygame.Rect(145, 130, 210, 50)
        )

        self.draw_text(
            f"SCORE: {self.score}",
            self.font_info,
            WHITE,
            250,
            155
        )

        self.draw_panel(
            pygame.Rect(545, 130, 210, 50)
        )

        self.draw_text(
            f"WORDS: {self.completed_words}",
            self.font_info,
            CYAN,
            650,
            155
        )

        self.draw_panel(
            pygame.Rect(420, 130, 160, 50)
        )

        self.draw_lives()

        if self.game_over:

            self.draw_game_over()

        else:

            level = self.word_manager.get_level(
                self.completed_words
            )

            self.draw_text(
                f"LEVEL {level}",
                self.font_info,
                YELLOW,
                SCREEN_WIDTH // 2,
                215
            )

            self.draw_word_progress()
            self.draw_input()
            self.draw_timer()

            if self.combo >= 2:

                self.draw_text(
                    f"COMBO x{self.combo}",
                    self.font_effect,
                    YELLOW,
                    SCREEN_WIDTH // 2,
                    550
                )

        self.draw_effects()

        # Sacudida de pantalla
        offset_x = 0
        offset_y = 0

        if self.shake_timer > 0:

            intensity = int(
                8 * self.shake_timer / self.shake_duration
            )

            offset_x = random.randint(
                -intensity, intensity
            )

            offset_y = random.randint(
                -intensity, intensity
            )

        self.screen.fill(BLACK)

        self.screen.blit(
            self.canvas,
            (offset_x, offset_y)
        )

        pygame.display.flip()

    # ======================================
    # BUCLE PRINCIPAL
    # ======================================

    def run(self):

        while self.running:

            dt = self.clock.tick(FPS) / 1000

            self.handle_events()

            if self.game_state == "menu":

                self.menu.update(dt)
                self.menu.draw()

                pygame.display.flip()

            else:

                self.update(dt)
                self.draw()

        self.audio.stop_music()
