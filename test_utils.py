import unittest
import utilities as utils
import time
from unittest.mock import patch
class TestUtilities(unittest.TestCase):
    
    def test_decorator_returns_result(self):
        
        @utils.getExecutionDuration
        def add(a,b):
            return a+b
        
        result = add(1,2)
        self.assertEqual(result,3)
    
    def test_decorator_with_no_return(self):
        
        @utils.getExecutionDuration
        def do_nothing():
            pass
        
        result = do_nothing()
        self.assertIsNone(result)
        
    def test_decorator_measures_execution_time(self):

        @utils.getExecutionDuration
        def example_func():
            time.sleep(0.5)
            return 1

        with patch('builtins.print') as mock_print:
            start = time.time()
            result = example_func()
            actual_duration = time.time() - start
            
            self.assertEqual(result, 1)

            printed_message = mock_print.call_args[0][0]

            duration = printed_message
            reported_time = float(duration)

            self.assertAlmostEqual(reported_time, actual_duration, delta=0.05)
            self.assertGreaterEqual(reported_time,0.5)

        
