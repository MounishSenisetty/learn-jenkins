import unittest

import wordstats


class TestWordstats(unittest.TestCase):
    def test_count_words(self):
        self.assertEqual(wordstats.count_words("to be or not to be"), 6)

    def test_count_empty(self):
        self.assertEqual(wordstats.count_words(""), 0)

    def test_most_common(self):
        self.assertEqual(wordstats.most_common("to be or not to be", 1), [("to", 2)])

    def test_ignores_case_and_punctuation(self):
        self.assertEqual(wordstats.most_common("Hi, hi. HI", 1), [("hi", 3)])


if __name__ == "__main__":
    unittest.main()
