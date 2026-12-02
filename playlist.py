import random

class Playlist:

    "Stores a playlist name and its list of songs"

    def __init__(self, name):
        self.name = name
        self.songs = []

    def add_song(self, song):
        "Takes a song and adds it to the playlist"
        self.songs.append(song)

    def find_song(self, song_name):
        "Finds the song with the given name or none if not found"
        for song in self.songs:
            if song.name.lower() == song_name.lower():
                return song
        return None

    def change_song(self, song_name, new_name="", new_singer="", new_genre=""):
        "Changes the song's name and singer and returns the new song. Return True if the song was found"
        song = self.find_song(song_name)
        if song is None:
            return False
        song.update(new_name, new_singer, new_genre)
        return True

    def remove_song(self, song_name):
        """Remove a song by name from the playlist. Return True if it was removed."""
        song = self.find_song(song_name)
        if song is None:
            return False
        self.songs.remove(song)
        return True

    def sort_songs(self):
        """Task 8: sort the songs by name, ascending (A to Z)."""
        self.songs.sort(key=lambda song: song.name.lower())

    def shuffle_songs(self):
        """Task 9: put the songs in a random order."""
        random.shuffle(self.songs)

    def __str__(self):
        return f"{self.name} ({len(self.songs)} songs)"

