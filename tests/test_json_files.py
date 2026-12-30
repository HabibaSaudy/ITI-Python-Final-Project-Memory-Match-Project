import json
import os
import tempfile
import unittest

from leaderboard.storing_data import load_results, save_result

SARA = {"Player Name": "Sara", "Difficulty": "Easy",
        "Score": 530, "Time": 40, "Attempts": 9}
ALI = {"Player Name": "Ali", "Difficulty": "Hard",
       "Score": 3060, "Time": 180, "Attempts": 24}


class TestResultsFile(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)          # deleted after each test
        self.path = os.path.join(folder.name, "results.json")

    def test_missing_file_gives_empty_list(self):
        self.assertEqual(load_results(self.path), [])

    def test_first_save_creates_file(self):
        save_result(self.path, SARA)
        self.assertTrue(os.path.exists(self.path))
        self.assertEqual(load_results(self.path), [SARA])

    def test_new_result_keeps_old_ones(self):
        save_result(self.path, SARA)
        save_result(self.path, ALI)
        self.assertEqual(load_results(self.path), [SARA, ALI])

    def test_same_player_can_appear_twice(self):
        save_result(self.path, SARA)
        save_result(self.path, SARA)
        self.assertEqual(len(load_results(self.path)), 2)

    def test_damaged_file_is_not_overwritten(self):
        with open(self.path, "w", encoding="utf-8") as file:
            file.write("not json")
        with self.assertRaises(json.JSONDecodeError):
            save_result(self.path, SARA)
        with open(self.path, encoding="utf-8") as file:
            self.assertEqual(file.read(), "not json")