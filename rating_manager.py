from song import Song
from artist import Artist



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

