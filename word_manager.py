
import pygame
import random
import json
import os

from settings import (
    BASE_WORD_TIME,
    MIN_WORD_TIME,
    WORDS_PER_LEVEL
)


class WordManager:

    def __init__(self):

        self.current_word = ""
        self.original_word = ""

        self.player_input = ""

        self.word_start_time = 0
        self.warning_played = False

        # Cargar vocabulario externo
        vocabulary_path = os.path.join(
            os.path.dirname(__file__),
            "vocabulary.json"
        )

        with open(vocabulary_path, "r", encoding="utf-8") as file:
            vocabulary_data = json.load(file)

        self.vocabulary = vocabulary_data["levels"]

        # Bolsa de palabras para evitar repeticiones
        self.word_bag = []
        self.bag_level = None

        self.new_word(0)

    # ======================================
    # NIVEL
    # ======================================

    def get_level(self, completed_words):

        level = completed_words // WORDS_PER_LEVEL + 1

        return min(level, 5)

    # ======================================
    # TIEMPO
    # ======================================

    def get_word_time(self, completed_words):

        level = self.get_level(completed_words)

        reduction = (level - 1) * 500

        return max(
            MIN_WORD_TIME,
            BASE_WORD_TIME - reduction
        )

    # ======================================
    # ELEGIR PALABRA
    # ======================================

    def choose_word(self, completed_words):

        level = self.get_level(completed_words)

        level_keys = ["A1", "A2", "B1", "B2", "C1"]
        level_key = level_keys[level - 1]

        # Crear una nueva bolsa cuando cambia el nivel
        # o se agotan las palabras disponibles.
        if (
            not self.word_bag
            or self.bag_level != level
        ):

            self.word_bag = self.vocabulary[level_key].copy()

            random.shuffle(self.word_bag)

            self.bag_level = level

        self.original_word = self.word_bag.pop()

        return self.original_word.upper()

    # ======================================
    # NUEVA PALABRA
    # ======================================

    def new_word(self, completed_words):

        self.current_word = self.choose_word(
            completed_words
        )

        self.player_input = ""

        self.word_start_time = pygame.time.get_ticks()

        self.warning_played = False
