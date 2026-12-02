from playlist import Playlist


class PlaylistManager:
    """Holds all the playlists and works on them as a collection."""

    def __init__(self):
        self.playlists = []

    def find_playlist(self, name):
        """Return the playlist with this name, or None if it is not found."""
        for playlist in self.playlists:
            if playlist.name.lower() == name.lower():
                return playlist
        return None

    def add_playlist(self, name):
        """Return the playlist with this name, creating it if it does not exist."""
        playlist = self.find_playlist(name)
        if playlist is None:
            playlist = Playlist(name)
            self.playlists.append(playlist)
        return playlist

    def rename_playlist(self, old_name, new_name):
        """Task 3: rename a playlist. Return True if it was renamed."""
        playlist = self.find_playlist(old_name)
        if playlist is None:
            return False
        if self.find_playlist(new_name) is not None:
            return False  # a playlist with the new name already exists
        playlist.name = new_name
        return True

    def remove_playlist(self, name):
        """Task 4: remove a playlist and all its songs. Return True if removed."""
        playlist = self.find_playlist(name)
        if playlist is None:
            return False
        self.playlists.remove(playlist)
        return True

    def sort_playlists(self):
        """Task 7: sort the playlists by name, ascending (A to Z)."""
        self.playlists.sort(key=lambda playlist: playlist.name.lower())

    def sort_all_songs(self):
        """Task 8: sort the songs in every playlist by name."""
        for playlist in self.playlists:
            playlist.sort_songs()

    def shuffle_all_songs(self):
        """Task 9: shuffle the songs in every playlist."""
        for playlist in self.playlists:
            playlist.shuffle_songs()

    def find_duplicates(self):
        """Task 6: find songs that appear more than once.
        Returns a list of (song, [playlist names]) for each duplicated song."""
        duplicates = []
        already_checked = []

        for playlist in self.playlists:
            for song in playlist.songs:
                # skip songs we have already looked at
                if any(song.is_duplicate_of(done) for done in already_checked):
                    continue
                already_checked.append(song)

                # count the song and note which playlists it is in
                count = 0
                found_in = []
                for other_playlist in self.playlists:
                    for other_song in other_playlist.songs:
                        if song.is_duplicate_of(other_song):
                            count += 1
                            if other_playlist.name not in found_in:
                                found_in.append(other_playlist.name)

                if count > 1:
                    duplicates.append((song, found_in))

        return duplicates