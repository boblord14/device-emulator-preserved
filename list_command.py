from command import Command

class List(Command):
    def get_name(self) -> str:
        pass

    def get_help(self) -> str:
        pass

    def is_valid_syntax(self, command: str) -> bool:
        pass

    def execute(self, command: str) -> bool:
        pass