import unittest,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from jobcheck import analyze
class T(unittest.TestCase):
 def test_fake(self):self.assertGreaterEqual(analyze('No interview, registration fee 2000, WhatsApp only, send NID copy')['score'],60)
 def test_real(self):self.assertLess(analyze('Interview at our Dhaka office, apply via company website')['score'],30)
if __name__=='__main__':unittest.main()
