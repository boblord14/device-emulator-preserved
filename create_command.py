from command import Command

class Create(Command):
    @property
    def get_name(self) -> str:
        return "create"
    
    @property
    def get_help(self) -> str:
        return "create [<serial number>] [<device name>]" \
        "\nCreates data for a new device. If no serial number or device name is specified, a unique one is made automatically." \
        " Registration of the device happens during this command."

    def is_valid_syntax(command: str) -> bool:
        pass

    def execute(command: str) -> bool:
        pass