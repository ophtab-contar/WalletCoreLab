# test_walletcorelab.py
"""
Tests for WalletCoreLab module.
"""

import unittest
from walletcorelab import WalletCoreLab

class TestWalletCoreLab(unittest.TestCase):
    """Test cases for WalletCoreLab class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = WalletCoreLab()
        self.assertIsInstance(instance, WalletCoreLab)
        
    def test_run_method(self):
        """Test the run method."""
        instance = WalletCoreLab()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
