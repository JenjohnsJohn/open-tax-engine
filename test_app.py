import unittest
import app


class TestCases(unittest.TestCase):
    def test_case_1(self):
        self.assertTrue(app.add_rate(105,1000) == (11,116))

    def test_case_2(self):
        self.assertTrue(app.add_rate(104,1000) == (10,114))

    def test_case_3(self):
        self.assertTrue(app.add_rate(0,100) == (0,0))

    def test_case_4(self):
        self.assertTrue(app.add_rate(105,1000) == app.add_rate(105,1000))

    def test_rejection(self):
        with self.assertRaises(ValueError):
            app.add_rate(-1,500)
