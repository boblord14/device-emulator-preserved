from command import Command
from create_command import Create
from list_command import List

import argparse

COMMANDS = [Create, List]

def list_commands():
    command_names = [command.get_name() for command in COMMANDS]
    return command_names

def _create_command_parser(subparsers: argparse._SubParserActions[argparse.ActionParser], command: Command):
    parser = subparsers.add_parser(command.get_name(), help=command.get_help())
    arguments = command.get_arguments()

    if not arguments:
        return parser

    for arg in arguments:
        parser.add_argument(arg.name, nargs=arg.nargs, default=arg.default)
    
    return parser

def create_all_command_parsers(subparsers: argparse._SubParserActions[argparse.ActionParser]):
    parser = [_create_command_parser(subparsers, command) for command in COMMANDS]
    return parser

def process_command(args) -> str:
    for command in COMMANDS:
        if args["command"] == command.get_name():
            command_instance = command()
            try:
                return command_instance.execute(args)
            except Exception as e:
                return e