import os

os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"  # hides pygame's welcome message
import pygame


class AudioPlayer:
    """Plays, pauses and stops the audio file of a song."""

    def __init__(self):
        self.base_folder = os.path.dirname(os.path.abspath(__file__))
        self.current_song = None
        self.paused = False
        try:
            pygame.mixer.init()
            self.ready = True
        except pygame.error:
            self.ready = False  # no sound device found

    def _full_path(self, file_path):
        """Make relative paths (like audio/song.mp3) relative to the project folder."""
        if os.path.isabs(file_path):
            return file_path
        return os.path.join(self.base_folder, file_path)

    def is_playing(self):
        return self.ready and not self.paused and pygame.mixer.music.get_busy()

    def play(self, song):
        """Play a song. Returns (True/False, message)."""
        if not song.file_path:
            return False, f"'{song.name}' has no audio file."

        path = self._full_path(song.file_path)
        if not os.path.isfile(path):
            return False, f"Audio file not found: {song.file_path}"
        if not self.ready:
            return False, "No sound device is available on this computer."

        try:
            pygame.mixer.music.load(path)
            pygame.mixer.music.play()
        except pygame.error:
            return False, f"'{song.file_path}' could not be played."

        self.current_song = song
        self.paused = False
        return True, f"Now playing: {song}"

    def pause(self):
        if not self.is_playing():
            return False, "Nothing is playing."
        pygame.mixer.music.pause()
        self.paused = True
        return True, "Playback paused."

    def resume(self):
        if not self.paused:
            return False, "Nothing is paused."
        pygame.mixer.music.unpause()
        self.paused = False
        return True, "Playback resumed."

    def stop(self):
        if not self.ready or self.current_song is None:
            return False, "Nothing is playing."
        pygame.mixer.music.stop()
        self.current_song = None
        self.paused = False
        return True, "Playback stopped."