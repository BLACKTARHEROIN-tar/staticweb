import unittest
from gencontent import extract_title

class TestGenContent(unittest.TestCase):
    def test_extract_1(self):
            input = "Welcome to my site.\n# Garden Notes"
            self.assertEqual(
                    extract_title(input),
                    "Garden Notes",
            ) 
            
    

