import argparse
from trailblazers_device_emulator.command_interpreter import create_all_command_parsers, process_command

def main():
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

if __name__ == "__main__":
    main()
