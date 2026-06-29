from command import Command
from create_command import Create
from list_command import List

def process_command(command: str) -> bool:
    #TODO change names associated with commands here to be less confusing and repetitive
    command_name = command.lower().split(" ")[0]

    if command_name == Create.get_name():
        c = Create()
        return c.execute(command)
    elif command_name == List.get_name():
        c = List()
        return c.execute(command)
    else:
        return False