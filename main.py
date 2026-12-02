from login_screen import LoginScreen
from playlist_manager import PlaylistManager
from audio_player import AudioPlayer
from menu import Menu


class App:
    """Main controller. Every screen or feature class gets called from here."""

    def __init__(self):
        self.login_screen = LoginScreen()
        self.manager = PlaylistManager()
        self.player = AudioPlayer()

    def run(self):
        if self.login_screen.run():
            self.show_dashboard()

    def show_dashboard(self):
        Menu(self.manager, self.player).run()


if __name__ == "__main__":
    App().run()