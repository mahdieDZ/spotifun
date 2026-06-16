from hashmap import HashMap

class Playlist:
    def __init__(self, playlist_id, name):
        self.id = playlist_id
        self.name = name
        self.songs = HashMap()  # {song_id: Song}


# PlaylistSets

class PlaylistSets:
    def __init__(self):
        self.max = 100
        self.playlists = []
        self.ids = []
        self.indexes = [-1] * self.max

    def add_playlist(self, playlist_id, playlist_name):

        if playlist_id < 0 or playlist_id >= self.max:
            print("ID out of range")
            return False

        if self.indexes[playlist_id] != -1:
            print("Playlist already exists")
            return False

        playlist = Playlist(playlist_id, playlist_name)
        self.playlists.append(playlist)
        self.ids.append(playlist_id)
        self.indexes[playlist_id] = len(self.playlists) - 1
        print(f"Playlist '{playlist_name}' created!")

        return True

    def add_music(self, playlist_id, song):

        if playlist_id < 0 or playlist_id >= self.max:
            print("ID out of range")
            return False

        index = self.indexes[playlist_id]

        if index == -1:
            print("Playlist doesn't exist")
            return False

        playlist = self.playlists[index]
        playlist.songs.put(song.id, song)
        print(f"Song '{song.name}' added to playlist '{playlist.name}'")

        return True

    def search_playlist(self, playlist_id):

        if playlist_id < 0 or playlist_id >= self.max:
            print("ID out of range")
            return None

        index = self.indexes[playlist_id]

        if index == -1:
            print("Playlist not found")
            return None

        playlist = self.playlists[index]

        print(f"Playlist ID: {playlist.id}, Name: {playlist.name}")
        print("Songs:")

        for s in playlist.songs.values():
            print(f" - {s.name} (ID {s.id}, Year {s.year})")

        return playlist

    def search_music(self, playlist_id, music_id):

        playL = self.search_playlist(playlist_id)

        if playL is None:
            return None

        song = playL.songs.get(music_id)

        if song is not None:
            print(f"Song found: {song.name}")
            return song

        print("Song not found in playlist")
        return None

    def delete_music(self, playlist_id, music_id):

        idx = self.indexes[playlist_id]

        if idx == -1:
            print("Playlist not found")
            return False

        pl = self.playlists[idx]

        if pl.songs.remove(music_id):
            print("Song removed from playlist")
            return True

        print("Song not found")
        return False

    def show_playlist(self, playlist_id):
        playL = self.search_playlist(playlist_id)
        if playL is None:
            return False

        vals = playL.songs.values()

        # sorting songs based om their year
        sorted_songs = sorted(vals, key=lambda x: x.year)
        print(f"=== Playlist {playL.name} ===")

        for s in sorted_songs:
            print(f"{s.year} - {s.name} (ID {s.id})")

        return True

