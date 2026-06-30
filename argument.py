class Argument:
    def __init__(self, name: str, nargs = None, default = None):
        self.name = name
        self.nargs = nargs
        self.default = default