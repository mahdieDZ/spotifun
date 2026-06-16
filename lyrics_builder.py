class LyricsBuilder:
    """
    Simple builder for lyrics: accumulate lines into internal array of strings,
    then produce combined string when requested.
    """
    def __init__(self):
        self.parts = []  # internal list of lines

    def add_line(self, line):
        self.parts.append(line)

    def build(self):
        # join with newline
        return "\n".join(self.parts)