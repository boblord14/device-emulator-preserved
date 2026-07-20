class Argument:
    def __init__(self, name: str, nargs = None, default = None, argtype=None, dest=None, action=None):
        self.name = name
        self.nargs = nargs
        self.default = default
        self.type = argtype
        self.dest = dest
        self.action = action