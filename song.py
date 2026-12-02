class Song:
    """Stores the details of one song."""

    def __init__(self, name, singer, genre, file_path=""):
        self.name = name
        self.singer = singer
        self.genre = genre
        self.file_path = file_path  # path to the audio file, blank if none

    def update(self, name="", singer="", genre=""):
        """Change the song details. A blank value keeps the old one."""
        if name:
            self.name = name
        if singer:
            self.singer = singer
        if genre:
            self.genre = genre

    def is_duplicate_of(self, other):
        """True if the other song has the same name and singer (ignoring case)."""
        return (self.name.lower() == other.name.lower()
                and self.singer.lower() == other.singer.lower())

    def __str__(self):
        return f"{self.name} - {self.singer} ({self.genre})"