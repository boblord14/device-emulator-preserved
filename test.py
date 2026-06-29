import unittest
import create_command

class TestDeviceEmulator(unittest.TestCase):
    def test_create_command(self):
        c = create_command.Create()
        self.assertIsNotNone(c.get_name())
        self.assertIsNotNone(c.get_help())

        correct_args_strings = ["create", "cReaTe", "create 10", "create 10 a", "create -h 10 a"]
        for args in correct_args_strings:
            self.assertTrue(c.is_valid_syntax(args))
        
        incorrect_args_strings = ["create a", "create a a", "create 10 a b", "create -h 1 2 3"]
        for args in incorrect_args_strings:
            self.assertFalse(c.is_valid_syntax(args))
   
        self.assertTrue(c.execute("create 10 a"))