class Song:
    def __init__(self, song_id, title, artist, duration_sec):
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.duration_sec = duration_sec

    def __str__(self):
        return f"{self.title} - {self.artist} ({self.duration_sec}s)"


class IPodPlayer:
    def __init__(self):
        self.playlist = []
        self.song_lookup = {}       #hashmap pairing each songID to it's position in playlist
        self.current_index = 0
        self.is_playing = False
        self._volume = 50           #encapsulation (attribute only for internal or subclass use only)

    def add_song(self, song):
        self.playlist.append(song)
        self.song_lookup[song.song_id] = len(self.playlist) - 1

    def get_current_song(self):
        if not self.playlist:
            return None
        return self.playlist[self.current_index]

    def toggle_play(self):
        self.is_playing = not self.is_playing
        return self.is_playing

    def next_track(self):
        if not self.playlist:
            return None
        self.current_index = (self.current_index + 1) % len(self.playlist)
        return self.get_current_song()

    def prev_track(self):
        if not self.playlist:
            return None
        self.current_index = (self.current_index - 1) % len(self.playlist)
        return self.get_current_song()

    def select_song(self, song_id):
        if song_id in self.song_lookup:
            self.current_index = self.song_lookup[song_id]
            self.is_playing = True
            return self.get_current_song()
        return None

    def change_volume(self, delta):
        new_volume = self._volume + delta

        if new_volume > 100:
            new_volume = 100
        elif new_volume < 0:
            new_volume = 0

        self._volume = new_volume
        return self._volume

    def get_volume(self):
        return self._volume


if __name__ == "__main__":
    pod = IPodPlayer()

    pod.add_song(Song("s1", "Blinding Lights", "The Weeknd", 200))
    pod.add_song(Song("s2", "Levitating", "Dua Lipa", 203))
    pod.add_song(Song("s3", "Starboy", "The Weeknd", 230))

    print("Now loaded:", pod.get_current_song())
    print("Playing?:", pod.toggle_play())
    print("Prev track (wraps to end):", pod.prev_track())
    print("Next track (wraps to start):", pod.next_track())
    print("Jump to s2:", pod.select_song("s2"))
    print("Volume +80 (clamped):", pod.change_volume(80))
    print("Volume -200 (clamped):", pod.change_volume(-200))