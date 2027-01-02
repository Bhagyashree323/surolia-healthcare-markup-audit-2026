from build import test
import unittest
class TestReview(unittest.TestCase):
 def test_denominators(self):
  self.assertEqual(test(),{'matched_pairs':3,'selected_stricter_specialty_pairs':3,'supplementary_examples':1,'official_page_rows':7})
if __name__=='__main__':
 unittest.main()
