from song import Song


class FileHandler:
    """Loads playlists from a text file and exports them to a text file."""

    def load_playlists(self, filename, manager):
        """Load songs from a file into the manager.
        Each line should look like: playlist | song | singer | genre
        Returns (songs_loaded, lines_skipped), or None if the file is not found."""
        songs_loaded = 0
        lines_skipped = 0

        try:
            with open(filename, "r", encoding="utf-8") as file:
                for line in file:
                    line = line.strip()
                    if not line:
                        continue  # ignore blank lines

                    parts = [part.strip() for part in line.split("|")]
                    if len(parts) not in (4, 5) or "" in parts[:4]:
                        lines_skipped += 1  # badly formatted line
                        continue

                    playlist_name, song_name, singer, genre = parts[:4]
                    file_path = parts[4] if len(parts) == 5 else ""
                    playlist = manager.add_playlist(playlist_name)
                    playlist.add_song(Song(song_name, singer, genre, file_path))
                    songs_loaded += 1
        except FileNotFoundError:
            return None

        return songs_loaded, lines_skipped

    def export_playlists(self, filename, manager):
        """Task 10: write each playlist on one line, followed by its songs.
        Returns True if the file was written, False if something went wrong."""
        try:
            with open(filename, "w", encoding="utf-8") as file:
                for playlist in manager.playlists:
                    if playlist.songs:
                        songs_text = "; ".join(str(song) for song in playlist.songs)
                    else:
                        songs_text = "(no songs)"
                    file.write(f"{playlist.name}: {songs_text}\n")
        except OSError:
            return False

        return True