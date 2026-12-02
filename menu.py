from song import Song
from file_handler import FileHandler

# ---------- Colours (ANSI codes) ----------
BABY_BLUE_BG = "\033[48;5;153m"   # baby blue background
BLACK = "\033[38;5;16m"           # black text
BLUE = "\033[38;5;33m"            # blue for messages
BURGUNDY = "\033[38;5;88m"        # burgundy for errors
RESET = "\033[0m"


class Menu:
    """Shows the options and carries out the user's choice."""

    WIDTH = 40

    def __init__(self, manager, player):
        self.manager = manager
        self.player = player
        self.file_handler = FileHandler()
        self.loaded_files = []
        # each option is (title, method to call)
        self.options = [
            ("Add song to a playlist", self.add_song),
            ("Change song in a playlist", self.change_song),
            ("Rename a playlist", self.rename_playlist),
            ("Remove a playlist", self.remove_playlist),
            ("Remove song from a playlist", self.remove_song),
            ("Show duplicate songs", self.show_duplicates),
            ("Sort playlists by name", self.sort_playlists),
            ("Sort songs in each playlist", self.sort_songs),
            ("Shuffle songs in each playlist", self.shuffle_songs),
            ("Export playlists to a file", self.export_playlists),
            ("Load playlists from a file", self.load_playlists),
            ("View all playlists", self.show_playlists),
            ("Play a song", self.play_song),
            ("Pause or resume playback", self.toggle_pause),
            ("Stop playback", self.stop_song),
        ]

    # ---------- Main loop ----------
    def run(self):
        """Keep showing the menu until the user chooses Exit."""
        while True:
            self._show_options()
            choice = self._ask("Choose an option: ")

            if choice == "0":
                self.player.stop()
                self._info("Goodbye!")
                break

            if choice.isdigit() and 1 <= int(choice) <= len(self.options):
                print()
                self.options[int(choice) - 1][1]()
            else:
                self._error("Invalid option. Please enter a number from the menu.")

            self._ask("\nPress Enter to return to the menu...")

    # ---------- Display helpers ----------
    def _panel(self, text=""):
        print(f"  {BABY_BLUE_BG}{BLACK} {text:<{self.WIDTH}} {RESET}")

    def _show_options(self):
        print()
        self._panel()
        self._panel("MAIN MENU".center(self.WIDTH))
        self._panel()
        for number, (title, _) in enumerate(self.options, start=1):
            self._panel(f"Option {number}. {title}")
        self._panel("Option 0. Exit")
        self._panel()

    def _ask(self, prompt):
        return input(f"  {BLUE}{prompt}{RESET}").strip()

    def _info(self, text):
        print(f"  {BLUE}{text}{RESET}")

    def _error(self, text):
        print(f"  {BURGUNDY}{text}{RESET}")

    def _report(self, result):
        """Show a player result (success, message) in blue or burgundy."""
        success, message = result
        if success:
            self._info(message)
        else:
            self._error(message)

    def _get_playlist(self):
        """Ask for a playlist name. Return the playlist, or None if not found."""
        name = self._ask("Playlist name: ")
        playlist = self.manager.find_playlist(name)
        if playlist is None:
            self._error(f"Playlist '{name}' was not found.")
        return playlist

    # ---------- Menu actions ----------
    def add_song(self):
        playlist_name = self._ask("Playlist name: ")
        song_name = self._ask("Song name: ")
        singer = self._ask("Singer name: ")
        genre = self._ask("Genre: ")
        file_path = self._ask("Audio file path (Enter for none): ")

        if "" in (playlist_name, song_name, singer, genre):
            self._error("All fields are required. Nothing was added.")
            return

        playlist = self.manager.find_playlist(playlist_name)
        if playlist is None:
            answer = self._ask(f"'{playlist_name}' does not exist. Create it? (y/n): ")
            if answer.lower() != "y":
                self._error("Nothing was added.")
                return
            playlist = self.manager.add_playlist(playlist_name)

        playlist.add_song(Song(song_name, singer, genre, file_path))
        self._info(f"'{song_name}' was added to {playlist.name}.")

    def change_song(self):
        playlist = self._get_playlist()
        if playlist is None:
            return

        song_name = self._ask("Song to change: ")
        self._info("Press Enter to keep a detail the same.")
        new_name = self._ask("New song name: ")
        new_singer = self._ask("New singer name: ")
        new_genre = self._ask("New genre: ")

        if playlist.change_song(song_name, new_name, new_singer, new_genre):
            self._info("Song details updated.")
        else:
            self._error(f"Song '{song_name}' was not found in {playlist.name}.")

    def rename_playlist(self):
        old_name = self._ask("Current playlist name: ")
        new_name = self._ask("New playlist name: ")

        if new_name == "":
            self._error("The new name cannot be blank.")
        elif self.manager.rename_playlist(old_name, new_name):
            self._info(f"Playlist renamed to '{new_name}'.")
        else:
            self._error("Could not rename. Check the playlist exists "
                        "and the new name is not already used.")

    def remove_playlist(self):
        playlist = self._get_playlist()
        if playlist is None:
            return

        answer = self._ask(f"Remove '{playlist.name}' and all its songs? (y/n): ")
        if answer.lower() == "y":
            self.manager.remove_playlist(playlist.name)
            self._info("Playlist removed.")
        else:
            self._info("Nothing was removed.")

    def remove_song(self):
        playlist = self._get_playlist()
        if playlist is None:
            return

        song_name = self._ask("Song to remove: ")
        if playlist.remove_song(song_name):
            self._info(f"'{song_name}' was removed from {playlist.name}.")
        else:
            self._error(f"Song '{song_name}' was not found in {playlist.name}.")

    def show_duplicates(self):
        duplicates = self.manager.find_duplicates()
        if not duplicates:
            self._info("No duplicate songs found.")
            return

        self._info("Duplicate songs found:")
        for song, playlist_names in duplicates:
            self._info(f"  {song.name} - {song.singer} is in: "
                       f"{', '.join(playlist_names)}")

    def sort_playlists(self):
        self.manager.sort_playlists()
        self._info("Playlists sorted by name (A to Z).")
        self.show_playlists()

    def sort_songs(self):
        self.manager.sort_all_songs()
        self._info("Songs in each playlist sorted by name (A to Z).")
        self.show_playlists()

    def shuffle_songs(self):
        self.manager.shuffle_all_songs()
        self._info("Songs in each playlist shuffled.")
        self.show_playlists()

    def export_playlists(self):
        if not self.manager.playlists:
            self._error("There are no playlists to export.")
            return

        filename = self._ask("File name (Enter for export.txt): ") or "export.txt"
        if self.file_handler.export_playlists(filename, self.manager):
            self._info(f"Playlists exported to {filename}.")
        else:
            self._error("The file could not be written.")

    def load_playlists(self):
        filename = self._ask("File name (Enter for playlists.txt): ") or "playlists.txt"

        if filename in self.loaded_files:
            self._error(f"{filename} has already been loaded.")
            return

        result = self.file_handler.load_playlists(filename, self.manager)
        if result is None:
            self._error(f"The file '{filename}' was not found.")
        else:
            songs_loaded, lines_skipped = result
            self.loaded_files.append(filename)
            self._info(f"{songs_loaded} songs loaded, {lines_skipped} lines skipped.")

    def show_playlists(self):
        if not self.manager.playlists:
            self._error("There are no playlists yet. Load a file or add a song.")
            return

        for playlist in self.manager.playlists:
            self._info(f"{playlist.name} ({len(playlist.songs)} songs)")
            for number, song in enumerate(playlist.songs, start=1):
                print(f"      {number}. {song}")

    def play_song(self):
        playlist = self._get_playlist()
        if playlist is None:
            return

        song_name = self._ask("Song to play: ")
        song = playlist.find_song(song_name)
        if song is None:
            self._error(f"Song '{song_name}' was not found in {playlist.name}.")
            return

        self._report(self.player.play(song))

    def toggle_pause(self):
        if self.player.paused:
            self._report(self.player.resume())
        else:
            self._report(self.player.pause())

    def stop_song(self):
        self._report(self.player.stop())