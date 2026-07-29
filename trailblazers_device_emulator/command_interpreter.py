from trailblazers_device_emulator.commands.command import Command
from trailblazers_device_emulator.commands.create_command import Create
from trailblazers_device_emulator.commands.list_command import List
from trailblazers_device_emulator.commands.upload import Upload
from trailblazers_device_emulator.commands.connectivity_test import ConnectivityTest

COMMANDS = [Create, List, Upload, ConnectivityTest]

def list_commands():
    command_names = [command.get_name() for command in COMMANDS]
    return command_names

def _create_command_parser(subparsers, command: Command):
    parser = subparsers.add_parser(command.get_name(), help=command.get_help())
    arguments = command.get_arguments()

    if not arguments:
        return parser
    
    for arg in arguments:
        if arg.dest:
            if arg.action == "store_true":
                parser.add_argument(arg.name, default=arg.default, dest=arg.dest, action=arg.action)
            else:
                parser.add_argument(arg.name, nargs=arg.nargs, default=arg.default, type=arg.type, dest=arg.dest, action=arg.action)
        else:
            if arg.action == "store_true":
                parser.add_argument(arg.name, default=arg.default, type=arg.type, action=arg.action)
            else:
                parser.add_argument(arg.name, nargs=arg.nargs, default=arg.default, type=arg.type, action=arg.action)
    return parser

def create_all_command_parsers(subparsers):
    parser = [_create_command_parser(subparsers, command) for command in COMMANDS]
    return parser

def process_command(args) -> str:
    for command in COMMANDS:
        if args["command"] == command.get_name():
            command_instance = command()
            try:
                return command_instance.execute(args)
            except Exception as e:
                return f"{type(e).__name__}: {str(e)}"