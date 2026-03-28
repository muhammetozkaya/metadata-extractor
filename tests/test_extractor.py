import unittest
import os
import sys

# Add src to path so we can import extractor logic
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from extractor import get_decimal_from_dms

class TestExtractor(unittest.TestCase):

    def test_get_decimal_from_dms(self):
        # Test N (North) coordinates
        # 41 deg, 0 min, 0 sec N -> 41.0
        dms_north = (41.0, 0.0, 0.0)
        self.assertEqual(get_decimal_from_dms(dms_north, 'N'), 41.0)
        
        # Test S (South) coordinates
        # 41 deg, 30 min, 0 sec S -> -41.5
        dms_south = (41, 30, 0)
        self.assertEqual(get_decimal_from_dms(dms_south, 'S'), -41.5)

    def test_get_decimal_from_dms_invalid(self):
        # Invalid input formats should be handled smoothly returning None
        self.assertIsNone(get_decimal_from_dms(["invalid", 2], 'N'))

    def test_basic_structure(self):
        self.assertTrue(True)

if __name__ == '__main__':
    unittest.main()
