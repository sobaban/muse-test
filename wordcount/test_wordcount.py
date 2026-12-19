import unittest

from wordcount import count


class TestCount(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(count(""), {"lines": 0, "words": 0, "chars": 0})

    def test_simple(self):
        self.assertEqual(count("hello world\n"), {"lines": 1, "words": 2, "chars": 12})

    def test_no_trailing_newline(self):
        self.assertEqual(count("a b\nc"), {"lines": 2, "words": 3, "chars": 5})


if __name__ == "__main__":
    unittest.main()
