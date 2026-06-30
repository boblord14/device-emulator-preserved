import unittest
import create_command
import list_command
import os

class TestDeviceEmulator(unittest.TestCase):
    #TODO increase coverage
    def test_create_command_syntax(self):
        c = create_command.Create()
        # Test get_name
        self.assertIsNotNone(c.get_name())
        # Test get_help
        self.assertIsNotNone(c.get_help())

        # Test is_valid_syntax
        correct_args_strings = ["create", "cReaTe", "create 10", "create 10 a", "create -h 10 a"]
        for args in correct_args_strings:
            self.assertTrue(c.is_valid_syntax(args))
        
        incorrect_args_strings = ["create a", "create a a", "create 10 a b", "create -h 1 2 3"]
        for args in incorrect_args_strings:
            self.assertFalse(c.is_valid_syntax(args))
    
    def test_create_command(self):
        DEVICE_PATH = "device.csv"
        if os.path.exists(DEVICE_PATH):
            os.remove(DEVICE_PATH)

        c = create_command.Create()
        
        incorrect_args_strings = ["create a", "create a a", "create 10 a b", "create -h 1 2 3"]
        for args in incorrect_args_strings:
            with self.assertRaises(Exception):
                c.execute(args)
        
        self.assertFalse(os.path.exists(DEVICE_PATH))

        self.assertTrue(c.execute("create 1 device0"))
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

        with self.assertRaises(Exception):
            c.execute("list")
        
        create_command.Create().execute("create 0 0")

        self.assertIsNotNone(c.execute("list"))