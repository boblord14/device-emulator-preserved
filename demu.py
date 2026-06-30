# sys import will be replaced with argparse
import argparse
from command_interpreter import create_all_command_parsers, process_command

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        prog="Device Emulator",
        description="Provides an interface to emulate counter devices for the sake of testing."
    )
    
    subparsers = parser.add_subparsers(dest="command")
    create_all_command_parsers(subparsers)

    args = parser.parse_args()
    if args.command:
        print(process_command(vars(args)))
    else:
        parser.print_help()