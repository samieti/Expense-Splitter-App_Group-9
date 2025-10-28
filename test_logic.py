import unittest
from settlement import Settlement

class TestSettlement(unittest.TestCase):
    def test_basic_settlement(self):
        balances = {'A': 50, 'B': -30, 'C': -20}
        expected = ['B owes A ₦30.00', 'C owes A ₦20.00']
        result = Settlement.compute_settlements(balances)
        self.assertEqual(result, expected)

if __name__ == '__main__':
    unittest.main()
