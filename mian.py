
from playlist import PlaylistSets
from broadcast_history import BroadcastHistory
from rating_manager import RatingManager
from artist import*
from lyrics_builder import *
from song import*
from deque_array import*


class SparseSet:
    def __init__(self):
        self.max = 100
        self.artists = []  # list of Artist
        self.ids = []  # list of int
        self.indexes = [-1] * self.max
        self.next_song_id = 1

    def add(self, artist):

        if artist.artist_id < 0 or artist.artist_id >= self.max:
            print("Error: ID out of range")
            return False

        if self.indexes[artist.artist_id] != -1:
            print("Error: ID already added")
            return False

        self.artists.append(artist)
        self.ids.append(artist.artist_id)
        self.indexes[artist.artist_id] = len(self.artists) - 1
        print(f" Artist '{artist.name}' added successfully! ")
        return True

    def remove(self, artist_id):

        if artist_id < 0 or artist_id >= self.max:
            print(" Error: ID out of range ")
            return False

        index = self.indexes[artist_id]
        if index == -1:
            print(f" Error: Artist with ID {artist_id} not found ")
            return False

        last_index = len(self.artists) - 1
        if index != last_index:
            self.artists[index] = self.artists[last_index]
            self.ids[index] = self.ids[last_index]
            swapped_id = self.ids[index]
            self.indexes[swapped_id] = index

        self.artists.pop()
        self.ids.pop()
        self.indexes[artist_id] = -1
        print(f" Artist with ID {artist_id} removed successfully! ")
        return True

    def search(self, artist_id):
        if artist_id < 0 or artist_id >= self.max:
            print(" Error: ID out of range ")
            return None
        index = self.indexes[artist_id]
        if index == -1:
            print(f" Error: Artist with ID {artist_id} not found ")
            return None
        artist = self.artists[index]
        print(f"Artist ID: {artist.artist_id}")
        print(f"Artist Name: {artist.name}")
        values = artist.songs.values()
        if len(values) == 0:
            print("No songs available.")
        else:
            print("Songs:")
            for s in values:
                print(f"  - {s.name} (ID:{s.id}, Year:{s.year}, Rating:{s.rating})")
        return artist

    def printAll(self):
        if len(self.artists) == 0:
            print("No artists available.")
            return
        print("*** All Artists ***")
        for artist in self.artists:
            print(f"ID: {artist.artist_id} | Name: {artist.name}")
            values = artist.songs.values()
            if len(values) == 0:
                print("   No songs.")
            else:
                for song in values:
                    print(f"   - {song.name} (ID {song.id}, Rating {song.rating})")
            print("---------------------")

    def deleteAll(self):
        self.artists = []
        self.ids = []
        self.indexes = [-1] * self.max
        self.next_song_id = 1
        print("All data cleared successfully!")

    def findSong(self, music_name):
        if len(self.artists) == 0:
            print("No artists available")
            return None
        for artist in self.artists:
            for song in artist.songs.values():
                if song.name == music_name:
                    print(f"Song found!")
                    print(f"Artist: {artist.name}")
                    print(f"Name: {song.name}")
                    print(f"ID: {song.id}")
                    print(f"Year: {song.year}")
                    print(f"Rating: {song.rating}")
                    return song
        print("Song not found")
        return None

    def deleteSong(self, artist_id, music_name):

        if artist_id < 0 or artist_id >= self.max:
            print("Artist ID out of range")
            return False

        index = self.indexes[artist_id]
        if index == -1:
            print("Artist doesn't exist")
            return False
        artist = self.artists[index]

        to_remove = None
        id = None
        obj = None
        for key, val in artist.songs.items():
            if val.name == music_name:
                id = key
                obj = val
                to_remove = key
                break

        if to_remove is None:
            print("Song not found.")
            return False

        artist.songs.remove(to_remove)

        for pl in playlists.playlists:
            pl.songs.remove(id)

        history.history.remove_by_id(id)
        ratings.update_on_delete(obj)

        print(f"Song '{music_name}' deleted successfully!")
        return True

    def findWord(self, artist_id, music_id, word):
        if artist_id < 0 or artist_id >= self.max:
            print("Artist ID out of range")
            return None
        index = self.indexes[artist_id]
        if index == -1:
            print("Artist doesn't exist")
            return None
        artist = self.artists[index]
        song = artist.songs.get(music_id)
        if song is None:
            print("Song not found")
            return None
        if word.lower() in song.lyrics.lower():
            print(f"Word '{word}' found in song '{song.name}'")
            return True
        else:
            print(f"Word '{word}' NOT found in song '{song.name}'")
            return False

    def countw(self, artist_id, music_id, word):
        if artist_id < 0 or artist_id >= self.max:
            print("Artist ID out of range")
            return 0
        index = self.indexes[artist_id]
        if index == -1:
            print("Artist doesn't exist")
            return 0
        artist = self.artists[index]
        song = artist.songs.get(music_id)
        if song is None:
            print("Song not found")
            return 0
        lyrics = song.lyrics.lower()
        w = word.lower()
        count = lyrics.count(w)
        print(f"Word '{word}' occurs {count} times in song '{song.name}'")
        return count

    def find_song_by_global_id(self, music_id):
        for artist in self.artists:
            if artist.songs.contains(music_id):
                return artist.songs.get(music_id)
        return None


# Playlist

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


class BroadcastHistory:

    def __init__(self, sparse_set):
        self.sparse_set = sparse_set
        self.history = DequeArray()

    def playm(self, artist_id, music_id):

        if artist_id < 0 or artist_id >= self.sparse_set.max:
            print("Artist ID out of range")
            return False

        index = self.sparse_set.indexes[artist_id]

        if index == -1:
            print("Artist doesn't exist")
            return False

        artist = self.sparse_set.artists[index]
        song = artist.songs.get(music_id)

        if song is None:
            print("Song not found")
            return False

        print(f"{song.name} is playing")
        self.history.append(song)

        return True

    def undo_playm(self):

        if len(self.history) < 2:
            print("No previous song to undo.")
            return None

        self.history.pop()
        last_song = self.history.peek_last()

        if last_song:
            print(f"Undo → Now playing: {last_song.name}")
        return last_song


class RatingManager:
    def __init__(self, sparse_set):
        self.sparse_set = sparse_set
        self.max_song = None
        self.min_song = None

    def update_on_add(self, song):

        if self.max_song is None or song.rating > self.max_song.rating:
            self.max_song = song

        if self.min_song is None or song.rating < self.min_song.rating:
            self.min_song = song

    def update_on_delete(self, deleted_song):

        if deleted_song == self.max_song or deleted_song == self.min_song:
            self.recalculate()

    def recalculate(self):

        self.max_song = None
        self.min_song = None
        for artist in self.sparse_set.artists:
            for s in artist.songs.values():

                if self.max_song is None or s.rating > self.max_song.rating:
                    self.max_song = s

                if self.min_song is None or s.rating < self.min_song.rating:
                    self.min_song = s

    def get_max_rated(self):

        if self.max_song is None:
            print("No songs in system.")
            return None

        print(f"Max Rated → {self.max_song.name} (Rating: {self.max_song.rating})")

        return self.max_song

    def get_min_rated(self):

        if self.min_song is None:
            print("No songs in system.")
            return None

        print(f"Min Rated → {self.min_song.name} (Rating: {self.min_song.rating})")

        return self.min_song


print("*** Spotifun ***")
print("*Enter commands*")


sparse_set = SparseSet()
playlists = PlaylistSets()
history = BroadcastHistory(sparse_set)
ratings = RatingManager(sparse_set)




while True:
    try:
        cmd = input().strip()
    except EOFError:
        break
    if cmd == "":
        continue

    parts = cmd.split()

    if parts[0] == "adds":
        if len (parts) < 3:
            print("Invalid command")
            continue
        try:
            artist_id = int(parts[1])
        except ValueError:
            print("Invalid artist id")
            continue
        name = " ".join(parts[2:])
        sparse_set.add(Artist(artist_id, name))

    elif parts[0] == "dels":
        if len(parts) != 2:
            print("Invalid command")
            continue
        try:
            sparse_set.remove(int(parts[1]))
        except ValueError:
            print("Invalid artist id")
            continue

    elif parts[0] == "finds":
        if len(parts) != 2:
            print("Invalid command")
            continue
        try:
            sparse_set.search(int(parts[1]))
        except ValueError:
            print("Invalid artist id")
            continue

    elif parts[0] == "prints":
        sparse_set.printAll()

    elif parts[0] == "cls":
        sparse_set.deleteAll()

    elif parts[0] == "findms":
        if len(parts) < 2:
            print("Invalid command")
            continue
        name = " ".join(parts[1:])
        sparse_set.findSong(name)

    elif parts[0] == "addms":
        if len(parts) < 2:
            print("Invalid command")
            continue
        music_name = " ".join(parts[1:])
        artist_name = input().strip()
        try:

            year = int(input("year : ").strip())
            rating = int(input("rating) :").strip())
        except ValueError:
            print("Invalid year or rating")
            continue
        print("lyrics //($end)")
        lb = LyricsBuilder()
        while True:
            line = input().rstrip("\n")
            if line == "$end":
                break
            lb.add_line(line)
        lyrics = lb.build()

        # find artist by name (first occurrence)
        artist_obj = None
        for a in sparse_set.artists:
            if a.name == artist_name:
                artist_obj = a
                break
        if artist_obj is None:
            print("Artist not found")
            continue

        # create song with global unique id
        new_id = sparse_set.next_song_id
        sparse_set.next_song_id = sparse_set.next_song_id + 1
        song = Song(new_id, year, music_name, rating, lyrics)
        artist_obj.songs.put(new_id, song)
        ratings.update_on_add(song)
        print(f"Song '{music_name}' added to artist '{artist_name}' with global ID {new_id}")

    elif parts[0] == "delms":
        if len(parts) != 3:
            print("Invalid command")
            continue
        try:
            artist_id = int(parts[1])
            music_id = int(parts[2])
        except ValueError:
            print("Invalid ids")
            continue
        if artist_id < 0 or artist_id >= sparse_set.max:
            print("Artist id out of range")
            continue
        artist_index = sparse_set.indexes[artist_id]
        if artist_index == -1:
            print("Artist not found")
            continue
        artist = sparse_set.artists[artist_index]
        target_song = artist.songs.get(music_id)
        if target_song is None:
            print("Song not found")
            continue
        # remove from artist
        artist.songs.remove(music_id)
        # remove from playlists
        for pl in playlists.playlists:
            pl.songs.remove(music_id)
        # remove from history
        history.history.remove_by_id(music_id)
        # update rating manager
        ratings.update_on_delete(target_song)
        print("Song removed")

    elif parts[0] == "searchw":
        if len(parts) != 4:
            print("Invalid command")
            continue
        try:
            sparse_set.findWord(int(parts[1]), int(parts[2]), parts[3])
        except ValueError:
            print("Invalid ids")
            continue

    elif parts[0] == "countw":
        if len(parts) != 4:
            print("Invalid command")
            continue
        try:
            sparse_set.countw(int(parts[1]), int(parts[2]), parts[3])
        except ValueError:
            print("Invalid ids")
            continue

    elif parts[0] == "addp":
        if len(parts) < 3:
            print("Invalid command")
            continue
        try:
            playlists.add_playlist(int(parts[1]), " ".join(parts[2:]))
        except ValueError:
            print("Invalid playlist id")
            continue

    elif parts[0] == "addmp":
        if len(parts) != 3:
            print("Invalid command")
            continue
        try:
            music_id = int(parts[1])
            playlist_id = int(parts[2])
        except ValueError:
            print("Invalid ids")
            continue
        song_obj = sparse_set.find_song_by_global_id(music_id)
        if song_obj is None:
            print("Song not found in system")
            continue
        playlists.add_music(playlist_id, song_obj)

    elif parts[0] == "searchp":
        if len(parts) != 2:
            print("Invalid command")
            continue
        try:
            playlists.search_playlist(int(parts[1]))
        except ValueError:
            print("Invalid playlist id")
            continue

    elif parts[0] == "searchmp":
        if len(parts) != 3:
            print("Invalid command")
            continue
        try:
            playlists.search_music(int(parts[1]), int(parts[2]))
        except ValueError:
            print("Invalid ids")
            continue

    elif parts[0] == "delmp":
        if len(parts) != 3:
            print("Invalid command")
            continue
        try:
            playlists.delete_music(int(parts[1]), int(parts[2]))
        except ValueError:
            print("Invalid ids")
            continue

    elif parts[0] == "showp":
        if len(parts) != 2:
            print("Invalid command")
            continue
        try:
            playlists.show_playlist(int(parts[1]))
        except ValueError:
            print("Invalid playlist id")
            continue

    elif parts[0] == "playm":
        if len(parts) != 3:
            print("Invalid command")
            continue
        try:
            history.playm(int(parts[1]), int(parts[2]))
        except ValueError:
            print("Invalid ids")
            continue

    elif parts[0] == "undo_playm":
        history.undo_playm()

    elif parts[0] == "get_max_rated":
        ratings.get_max_rated()

    elif parts[0] == "get_min_rated":
        ratings.get_min_rated()

    elif parts[0] == "exit":
        print("Bye!")
        break

    else:
        print("Unknown command!")
