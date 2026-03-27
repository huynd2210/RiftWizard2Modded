import traceback
import unittest
import sys

try:
    loader = unittest.TestLoader()
    suite = loader.discover('src/tests')
    with open('test_results.txt', 'w') as f:
        runner = unittest.TextTestRunner(stream=f, verbosity=2)
        runner.run(suite)
except Exception as e:
    with open('test_results.txt', 'w') as f:
        traceback.print_exc(file=f)
