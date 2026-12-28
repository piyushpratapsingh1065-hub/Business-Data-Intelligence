import unittest 
from src.validation import validate_business
class TestBusinessValidation(unittest.TestCase):
    def test_valid_business(self):
        Business= {'business_name':'BrightTech Solutions', 'email': 'contact@brighttech.test', 'city': 'Delhi', 'industry': 'IT'}
        result = validate_business(Business)
        self.assertEqual(result,True)
    def test_invalid_business(self):
        Invalid_Businesses={'business_name': 'Skyline Traders', 'email': '', 'city': 'Kolkata', 'industry': 'Trading'}
        result=validate_business(Invalid_Businesses)
        self.assertEqual(result,False)
