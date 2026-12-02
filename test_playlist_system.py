import os
import tempfile
import unittest

from login_screen import LoginScreen
from song import Song
from playlist import Playlist
from playlist_manager import PlaylistManager
from file_handler import FileHandler


class TestLogin(unittest.TestCase):
    """Feature: user authentication."""

    def setUp(self):
        self.login = LoginScreen()

    def test_valid_credentials(self):
        self.assertTrue(self.login.check_credentials("user123", "Givemetheykey123"))

    def test_wrong_password(self):
        self.assertFalse(self.login.check_credentials("user123", "wrong"))

    def test_wrong_username(self):
        self.assertFalse(self.login.check_credentials("someone", "Givemethakey123"))

    def test_credentials_are_case_sensitive(self):
        self.assertFalse(self.login.check_credentials("USER123", "givemethekey123"))


class TestPlaylist(unittest.TestCase):
    """Features: add, change, remove, sort and shuffle songs."""

    def setUp(self):
        self.playlist = Playlist("Workout")
        self.playlist.add_song(Song("Stronger", "Kanye West", "Hip Hop"))
        self.playlist.add_song(Song("Africa", "Toto", "Rock"))

    def test_add_song(self):
        self.playlist.add_song(Song("Blank Space", "Taylor Swift", "Pop"))
        self.assertEqual(len(self.playlist.songs), 3)
        self.assertIsNotNone(self.playlist.find_song("Blank Space"))

    def test_change_song(self):
        result = self.playlist.change_song("africa", new_genre="Pop")
        self.assertTrue(result)
        self.assertEqual(self.playlist.find_song("Africa").genre, "Pop")
        self.assertEqual(self.playlist.find_song("Africa").singer, "Toto")

    def test_change_missing_song(self):
        self.assertFalse(self.playlist.change_song("Missing", new_genre="Pop"))

    def test_remove_song(self):
        self.assertTrue(self.playlist.remove_song("Stronger"))
        self.assertIsNone(self.playlist.find_song("Stronger"))
        self.assertEqual(len(self.playlist.songs), 1)

    def test_remove_missing_song(self):
        self.assertFalse(self.playlist.remove_song("Missing"))
        self.assertEqual(len(self.playlist.songs), 2)

    def test_sort_songs(self):
        self.playlist.sort_songs()
        names = [song.name for song in self.playlist.songs]
        self.assertEqual(names, ["Africa", "Stronger"])

    def test_shuffle_keeps_all_songs(self):
        before = sorted(song.name for song in self.playlist.songs)
        self.playlist.shuffle_songs()
        after = sorted(song.name for song in self.playlist.songs)
        self.assertEqual(before, after)


class TestPlaylistManager(unittest.TestCase):
    """Features: rename, remove and sort playlists, find duplicates."""

    def setUp(self):
        self.manager = PlaylistManager()
        self.manager.add_playlist("Workout")
        self.manager.add_playlist("Chill")
        self.manager.add_playlist("Road Trip")

    def test_rename_playlist(self):
        self.assertTrue(self.manager.rename_playlist("Chill", "Soft Girl Music"))
        self.assertIsNotNone(self.manager.find_playlist("Soft Girl Music"))
        self.assertIsNone(self.manager.find_playlist("Chill"))

    def test_rename_to_existing_name(self):
        self.assertFalse(self.manager.rename_playlist("Chill", "Workout"))

    def test_rename_missing_playlist(self):
        self.assertFalse(self.manager.rename_playlist("Nope", "Anything"))

    def test_remove_playlist_removes_its_songs(self):
        self.manager.find_playlist("Workout").add_song(Song("Stronger", "Kanye West", "Hip Hop"))
        self.assertTrue(self.manager.remove_playlist("Workout"))
        self.assertIsNone(self.manager.find_playlist("Workout"))
        self.assertEqual(len(self.manager.playlists), 2)

    def test_sort_playlists(self):
        self.manager.sort_playlists()
        names = [playlist.name for playlist in self.manager.playlists]
        self.assertEqual(names, ["Chill", "Road Trip", "Workout"])

    def test_find_duplicates(self):
        self.manager.find_playlist("Workout").add_song(Song("Blinding Lights", "The Weeknd", "Pop"))
        self.manager.find_playlist("Chill").add_song(Song("blinding lights", "the weeknd", "Pop"))
        self.manager.find_playlist("Road Trip").add_song(Song("Africa", "Toto", "Rock"))

        duplicates = self.manager.find_duplicates()
        self.assertEqual(len(duplicates), 1)
        song, playlist_names = duplicates[0]
        self.assertEqual(song.name, "Blinding Lights")
        self.assertEqual(playlist_names, ["Workout", "Chill"])

    def test_no_duplicates(self):
        self.manager.find_playlist("Workout").add_song(Song("Africa", "Toto", "Rock"))
        self.manager.find_playlist("Chill").add_song(Song("Africa", "Someone Else", "Pop"))
        self.assertEqual(self.manager.find_duplicates(), [])


class TestFileHandler(unittest.TestCase):
    """Features: load playlists from a file and export them."""

    def setUp(self):
        self.file_handler = FileHandler()
        self.manager = PlaylistManager()
        self.temp_dir = tempfile.TemporaryDirectory()

    def tearDown(self):
        self.temp_dir.cleanup()

    def _path(self, name):
        return os.path.join(self.temp_dir.name, name)

    def test_load_playlists(self):
        path = self._path("songs.txt")
        with open(path, "w", encoding="utf-8") as file:
            file.write("Workout | Stronger | Kanye West | Hip Hop\n")
            file.write("Workout | Africa | Toto | Rock\n")
            file.write("Chill | Redbone | Childish Gambino | R&B\n")

        result = self.file_handler.load_playlists(path, self.manager)
        self.assertEqual(result, (3, 0))
        self.assertEqual(len(self.manager.playlists), 2)
        self.assertEqual(len(self.manager.find_playlist("Workout").songs), 2)

    def test_load_skips_bad_lines(self):
        path = self._path("songs.txt")
        with open(path, "w", encoding="utf-8") as file:
            file.write("Workout | Only Two Parts\n")
            file.write("\n")
            file.write("Workout | Africa | Toto | Rock\n")

        result = self.file_handler.load_playlists(path, self.manager)
        self.assertEqual(result, (1, 1))

    def test_load_missing_file(self):
        result = self.file_handler.load_playlists(self._path("missing.txt"), self.manager)
        self.assertIsNone(result)

    def test_export_playlists(self):
        self.manager.add_playlist("Workout").add_song(Song("Stronger", "Kanye West", "Hip Hop"))
        self.manager.add_playlist("Chill")
        path = self._path("export.txt")

        self.assertTrue(self.file_handler.export_playlists(path, self.manager))
        with open(path, encoding="utf-8") as file:
            lines = file.read().splitlines()
        self.assertEqual(lines[0], "Workout: Stronger - Kanye West (Hip Hop)")
        self.assertEqual(lines[1], "Chill: (no songs)")


if __name__ == "__main__":
    unittest.main()