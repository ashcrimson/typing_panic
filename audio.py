import pygame
import os

from settings import SOUND_PATH


class Audio:

    def __init__(self):

        pygame.mixer.set_num_channels(16)

        self.sounds = {}

        self.load_sounds()

        # Musica inicial del menu
        self.play_music("boot.mp3")

    def load_sounds(self):

        sound_files = {
            "key": "key.mp3",
            "correct": "correct.mp3",
            "warning": "warning.mp3",
            "damage": "damage.mp3",
            "gameover": "gameover.mp3"
        }

        for name, filename in sound_files.items():

            path = os.path.join(SOUND_PATH, filename)

            if os.path.exists(path):

                try:
                    self.sounds[name] = pygame.mixer.Sound(path)

                except pygame.error as error:
                    print(f"Error cargando {filename}: {error}")

            else:
                print(f"Sonido no encontrado: {path}")

    # ======================================
    # MUSICA
    # ======================================

    def play_music(self, filename):

        path = os.path.join(SOUND_PATH, filename)

        if os.path.exists(path):

            try:

                pygame.mixer.music.stop()
                pygame.mixer.music.load(path)
                pygame.mixer.music.set_volume(0.35)
                pygame.mixer.music.play(-1)

                print(f"Reproduciendo musica: {filename}")

            except pygame.error as error:

                print(f"Error cargando musica: {error}")

        else:

            print(f"Musica no encontrada: {path}")

    # ======================================
    # EFECTOS
    # ======================================

    def play(self, name):

        sound = self.sounds.get(name)

        if sound is not None:
            sound.play()

    def stop_music(self):

        pygame.mixer.music.stop()
