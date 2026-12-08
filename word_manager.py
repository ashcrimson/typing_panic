import pygame
import random

from settings import (
    BASE_WORD_TIME,
    MIN_WORD_TIME,
    WORDS_PER_LEVEL,
    SHORT_WORDS,
    MEDIUM_WORDS,
    LONG_WORDS
)


class WordManager:

    def __init__(self):

        self.current_word = ""
        self.player_input = ""

        self.word_start_time = 0
        self.warning_played = False

        self.new_word(0)

    def get_level(self, completed_words):

        return completed_words // WORDS_PER_LEVEL + 1

    def get_word_time(self, completed_words):

        level = self.get_level(completed_words)

        reduction = (level - 1) * 500

        return max(
            MIN_WORD_TIME,
            BASE_WORD_TIME - reduction
        )

    def choose_word(self, completed_words):

        level = self.get_level(completed_words)

        if level == 1:
            weights = [6, 3, 1]

        elif level == 2:
            weights = [5, 3, 2]

        elif level == 3:
            weights = [3, 3, 3]

        else:
            weights = [2, 3, 5]

        category = random.choices(
            ["short", "medium", "long"],
            weights=weights
        )[0]

        if category == "short":
            return random.choice(SHORT_WORDS)

        elif category == "medium":
            return random.choice(MEDIUM_WORDS)

        return random.choice(LONG_WORDS)

    def new_word(self, completed_words):

        self.current_word = self.choose_word(completed_words)

        self.player_input = ""

        self.word_start_time = pygame.time.get_ticks()

        self.warning_played = False