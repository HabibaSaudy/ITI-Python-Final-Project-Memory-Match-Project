import unittest
from game.player import validate_name


class TestPlayerName(unittest.TestCase):
    def test_valid_names(self):
        for name in ["Sara", "  Sara  ", "Ali 2", "Al", "A" * 15]:
            with self.subTest(name=name):
                self.assertIsNone(validate_name(name))

    def test_invalid_names(self):
        for name in ["", "   ", "A", "A" * 16, "2Ali", "Ali_99!"]:
            with self.subTest(name=name):
                self.assertIsNotNone(validate_name(name))

if __name__ == "__main__":
    unittest.main()