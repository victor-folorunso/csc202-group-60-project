
import unittest
from economy.indicators import GDPIndicator

class TestGDPIndicator(unittest.TestCase):
    def test_recession_detection(self):
        data = {'gdp': [
            {'year': 2020, 'value': 1000},
            {'year': 2021, 'value': 950},
            {'year': 2022, 'value': 900},
        ]}
        self.assertTrue(GDPIndicator.is_recession(data))

    def test_no_recession(self):
        data = {'gdp': [
            {'year': 2020, 'value': 1000},
            {'year': 2021, 'value': 1100},
            {'year': 2022, 'value': 1200},
        ]}
        self.assertFalse(GDPIndicator.is_recession(data))

if __name__ == "__main__":
    unittest.main()
