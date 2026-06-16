from deque_array import DequeArray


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


