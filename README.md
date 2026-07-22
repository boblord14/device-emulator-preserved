# Trail Planner Device Emulator
The Device Emulator is a set of programs meant to simulate the behaviors of a real trail counter version 2 device. To run the Device Emulator run demu.py, which can be done as `py -m demu` or `python -m demu`, followed by any sub-commands.

This is a Python3 program developed in Python 3.14.2, at least version 3.6 is required to run it, however functionality for pre 3.14 versions has not been tested extensively.
## demu
This is the main command for the device emulator. Running it with no subcommands will print out the help string for the device emulator.
## Options
### -h, --help
Using this option will print out a help message for the given command/sub-command
## Sub-Commands
### create [\<serial number\>] [\<device name\>]
Creates data for a new device in `device.csv`. If `device.csv` does not exist, it will be automatically created and populated with the appropriate header. If no serial number or device name is specified, a 10 digit one is made randomly. Device registration is not currently implemented but it will take place during this command.

If the headers of `device.csv` are changed in future updates you will have to delete `device.csv` and create a new one by running this command or update the header and each device manually.
### list
Returns a list of all devices stored in `device.csv`. Will not work if `device.csv` does not exist.
### upload [device name] [trail data json path]
### conntest [device name] [device data json path]
## Required Modules
### Cryptography
Used to encrypt TLS communication.
## Unit Testing
Unit tests are done in the python unittest module. In order to run unit tests for this program run `py -m unittest` or `python -m unittest`.