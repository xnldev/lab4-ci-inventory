"""Test runner generating JUnit XML reports for Jenkins."""
import sys
import unittest
import xmlrunner

if __name__ == "__main__":
    loader = unittest.TestLoader()
    suite = loader.discover(start_dir=".", pattern="test_*.py")
    runner = xmlrunner.XMLTestRunner(output="test-reports")
    result = runner.run(suite)
    sys.exit(0 if result.wasSuccessful() else 1)
