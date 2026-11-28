# Python - Test-driven development

This project covers interactive tests with doctest and unit tests with
unittest, applied to small functions written test-first.

## Running the tests

    python3 -m doctest ./tests/*.txt
    python3 -m unittest tests.6-max_integer_test

## Files

| File | Description |
|------|-------------|
| 0-add_integer.py | Adds two integers or floats |
| tests/0-add_integer.txt | Doctests for add_integer |
| 2-matrix_divided.py | Divides every element of a matrix |
| tests/2-matrix_divided.txt | Doctests for matrix_divided |
| 3-say_my_name.py | Prints a first and last name |
| tests/3-say_my_name.txt | Doctests for say_my_name |
| 4-print_square.py | Prints a square with # |
| tests/4-print_square.txt | Doctests for print_square |
| 5-text_indentation.py | Prints text with two new lines after . ? : |
| tests/5-text_indentation.txt | Doctests for text_indentation |
| 6-max_integer.py | The function tested by the unit tests |
| tests/6-max_integer_test.py | Unit tests for max_integer |
| 100-matrix_mul.py | Multiplies two matrices without any module |
| tests/100-matrix_mul.txt | Doctests for matrix_mul |
| 101-lazy_matrix_mul.py | Multiplies two matrices with NumPy |
| tests/101-lazy_matrix_mul.txt | Doctests for lazy_matrix_mul |
