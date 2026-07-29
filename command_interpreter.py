from commands.command import Command
from commands.create_command import Create
from commands.list_command import List
from commands.upload import Upload
from commands.connectivity_test import ConnectivityTest
from commands.renew import Renew
from commands.reregister import Reregister

COMMAND_LIST = [Create, List, Upload, ConnectivityTest, Renew, Reregister]
COMMAND_DICT = {command.get_name(): command for command in COMMAND_LIST}

def list_commands():
    command_names = [command.get_name() for command in COMMAND_LIST]
    return command_names

def _create_command_parser(subparsers, command: Command):
    parser = subparsers.add_parser(command.get_name(), help=command.get_help())
    arguments = command.get_arguments()

    if arguments:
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
    parser = [_create_command_parser(subparsers, command) for command in COMMAND_LIST]
    return parser

def process_command(args: dict) -> str:
    if not "command" in args:
        raise(Exception(f"A key value pair with \'command\' as the key and the name of a valid command as the value is needed in args."))
    if args["command"] in COMMAND_DICT:
        command = COMMAND_DICT[args["command"]]
        command_instance = command()
        try:
            return command_instance.execute(args)
        except Exception as e:
            return f"{type(e).__name__}: {str(e)}"
    else:
        raise(Exception(f"Command \'{args["command"]}\' not found"))