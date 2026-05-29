import unittest
from unittest.mock import patch
import io
from src.degreesconv.converter import c2f, f2c
from src.degreesconv.__main__ import main


class TestConverter(unittest.TestCase):
    def test_c2f(self):
        self.assertEqual(c2f(0), 32.0)
        self.assertEqual(c2f(100), 212.0)
        self.assertAlmostEqual(c2f(-40), -40.0)

    def test_f2c(self):
        self.assertEqual(f2c(32), 0.0)
        self.assertEqual(f2c(212), 100.0)
        self.assertAlmostEqual(f2c(-40), -40.0)
    

class TestCLI(unittest.TestCase):

    @patch('sys.argv', ['degreesconv', 'c2f', '0', '100', 'abc'])
    @patch('sys.stdout', new_callable=io.StringIO)

    def test_c2f_multiple_args(self, mock_stdout):
        main()
        output = mock_stdout.getvalue()

        self.assertIn("0.0 C = 32.00 F", output)
        self.assertIn("100.0 C = 212.00 F", output)
        self.assertIn("Error: 'abc' is not a valid number", output)


    @patch('sys.argv', ['degreesconv', 'f2c', '32', '212'])
    @patch('sys.stdout', new_callable=io.StringIO)

    def test_f2c_multiple_args(self, mock_stdout):
        main()
        output = mock_stdout.getvalue()
        self.assertIn("32.0 F = 0.00 C", output)
        self.assertIn("212.0 F = 100.00 C", output)


    @patch('sys.argv', ['degreesconv'])
    @patch('sys.stdout', new_callable=io.StringIO)

    def test_no_args_shows_help(self, mock_stdout):
        main()
        output = mock_stdout.getvalue()

        self.assertIn("Available commands:", output)


    @patch('sys.argv', ['degreesconv', 'afdalfjka'])
    @patch('sys.stdout', new_callable=io.StringIO)

    def test_unknown_command(self, mock_stdout):
        main()
        output = mock_stdout.getvalue()

        self.assertIn("Available commands:", output)


    @patch('sys.argv', ['degreesconv', 'c2f'])
    @patch('sys.stdout', new_callable=io.StringIO)

    def test_c2f_no_params(self, mock_stdout):
        main()
        output = mock_stdout.getvalue()
        
        self.assertIn("Usage: degreesconv c2f <num1> <num2> ...", output)


    @patch('sys.argv', ['degreesconv', 'f2c'])
    @patch('sys.stdout', new_callable=io.StringIO)

    def test_f2c_no_params(self, mock_stdout):
        main()
        output = mock_stdout.getvalue()
        
        self.assertIn("Usage: degreesconv f2c <num1> <num2> ...", output)


if __name__ == '__main__':
    unittest.main()