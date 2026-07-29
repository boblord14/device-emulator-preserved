import unittest
import trailblazers_device_emulator.commands.create_command as create_command
import trailblazers_device_emulator.commands.list_command as list_command
import os

class TestDeviceEmulator(unittest.TestCase):
    def test_create_command(self):
        c = create_command.Create()

        # Test get_name
        self.assertIsNotNone(c.get_name())
        # Test get_help
        self.assertIsNotNone(c.get_help())

        DEVICE_PATH = "device.csv"
        if os.path.exists(DEVICE_PATH):
            os.remove(DEVICE_PATH)
        
        self.assertTrue(c.execute({"command": "create", "serial number": "0", "device name": "0", "no-register": True}))
        self.assertTrue(os.path.exists(DEVICE_PATH))
    
    def test_list_command(self):
        DEVICE_PATH = "device.csv"
        if os.path.exists(DEVICE_PATH):
            os.remove(DEVICE_PATH)

        c = list_command.List()
        # Test get_name
        self.assertIsNotNone(c.get_name())
        # Test get_help
        self.assertIsNotNone(c.get_help())
        
        create = create_command.Create()
        create.execute({"command": "create", "serial number": "0", "device name": "0"})

        self.assertIsNotNone(c.execute({"command": "list"}))
        if os.path.exists(DEVICE_PATH):
            os.remove(DEVICE_PATH)