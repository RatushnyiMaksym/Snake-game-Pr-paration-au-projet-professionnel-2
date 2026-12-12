from pathlib import Path

import pygame

SOUND_DIR = Path(__file__).resolve().parent.parent / "static" / "sound"

EFFECT_FILES = {
    "click": "click.wav",
    "eat": "eat.mp3",
    "death": "death.mp3",
}
MUSIC_FILE = "music.mp3"


class SoundManager:
    def __init__(self, settings):
        self.settings = settings            # le MEME dictionnaire que win.settings
        self.enabled = False
        self.effects = {}

        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init()
            self.enabled = True
        except pygame.error as error:       # pas de carte son : le jeu doit quand meme demarrer
            print("Audio indisponible :", error)
            return

        for name, filename in EFFECT_FILES.items():
            try:
                self.effects[name] = pygame.mixer.Sound(SOUND_DIR / filename)
            except (FileNotFoundError, pygame.error) as error:
                print(f"Son '{name}' introuvable ({filename}) :", error)
        self.applyVolumes()

    # ----- volumes -----
    def _muted(self):
        return self.settings.get("muted", False)

    def applyVolumes(self):
        """A appeler des qu'un reglage de son change (curseurs, bouton muet)."""
        if not self.enabled:
            return
        music = 0 if self._muted() else self.settings.get("music", 70) / 100
        effects = 0 if self._muted() else self.settings.get("effects", 70) / 100
        pygame.mixer.music.set_volume(music)
        for sound in self.effects.values():
            sound.set_volume(effects)

    # ----- effets -----
    def play(self, name):
        if self.enabled and not self._muted() and name in self.effects:
            self.effects[name].play()

    # ----- musique -----
    def playMusic(self, loops=-1):
        """loops=-1 : en boucle. Ne relance pas si elle joue deja."""
        if not self.enabled or pygame.mixer.music.get_busy():
            return
        try:
            pygame.mixer.music.load(SOUND_DIR / MUSIC_FILE)
        except (FileNotFoundError, pygame.error) as error:
            print("Musique introuvable :", error)
            return
        pygame.mixer.music.play(loops)
        self.applyVolumes()

    def stopMusic(self, fadeout_ms=0):
        if self.enabled:
            if fadeout_ms:
                pygame.mixer.music.fadeout(fadeout_ms)
            else:
                pygame.mixer.music.stop()

    def pauseMusic(self):
        if self.enabled:
            pygame.mixer.music.pause()

    def resumeMusic(self):
        if self.enabled:
            pygame.mixer.music.unpause()