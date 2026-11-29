import sys
import unittest
from importlib import import_module

try:
    XMLTestRunner = import_module("xmlrunner").XMLTestRunner
except ImportError:
    XMLTestRunner = None

if __name__ == "__main__":
    loader = unittest.TestLoader()
    suite = loader.discover(start_dir=".", pattern="test_*.py")
    if XMLTestRunner is None:
        runner = unittest.TextTestRunner()
    else:
        runner = XMLTestRunner(output="test-reports")
    result = runner.run(suite)
    sys.exit(0 if result.wasSuccessful() else 1)
