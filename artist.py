from hashmap import HashMap


class Artist:
    def __init__(self, artist_id, name):
        self.artist_id = artist_id
        self.name = name
        # songs:{song_id: Song}
        self.songs = HashMap()