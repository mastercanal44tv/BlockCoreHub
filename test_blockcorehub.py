# test_blockcorehub.py
"""
Tests for BlockCoreHub module.
"""

import unittest
from blockcorehub import BlockCoreHub

class TestBlockCoreHub(unittest.TestCase):
    """Test cases for BlockCoreHub class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockCoreHub()
        self.assertIsInstance(instance, BlockCoreHub)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockCoreHub()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
