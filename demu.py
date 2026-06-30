# sys import will be replaced with argparse
import sys
from command_interpreter import process_command

if __name__ == "__main__":
    #TODO implement argparse
    arguments = sys.argv
    if len(arguments) > 1:
        command = " ".join(arguments[1:]) # only to work with current implementation, WILL BE CHANGED
        print(process_command(command))