from command import Command
from create_command import Create
from list_command import List

def process_command(command: str) -> str:
    #TODO change names associated with commands here to be less confusing and repetitive
    command_name = command.lower().split(" ")[0]

    if command_name == Create.get_name():
        c = Create()
        try:
            return c.execute(command)
        except Exception as e:
            return e
    elif command_name == List.get_name():
        c = List()
        try:
            return c.execute(command)
        except Exception as e:
            return e
    else:
        return "Command not found"