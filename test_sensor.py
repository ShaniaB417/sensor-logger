# Test file for sensor.py 

from sensor import count_readings, avg_readings, highest_reading, count_above , reading_parser

def test_count_normal_list(): 
    assert count_readings([512,498,530]) == 3

def test_count_empty_list(): 
    assert count_readings([]) == 0 

def test_avg_normal_list(): 
    assert avg_readings([512,498,530]) == 513.3333333333334

def test_avg_empty_list(): 
    assert avg_readings([]) == 0

def test_highest_normal_list(): 
    assert highest_reading([512,498,530]) == 530

def test_highest_empty_list():
    assert highest_reading([]) is None 

def test_highest_one_element_list():
    assert highest_reading([512]) == 512

def test_count_above_normal_list(): 
    assert count_above([512,498,530], 500) == 2

def test_count_above_empty_list(): 
    assert count_above([], 500) == 0 

def test_count_above_equal_to_threshold(): 
    assert count_above([512,498,530], 512) == 1

def test_count_above_threshold(): 
    assert count_above([512,498,530], 600) == 0

def test_reading_parser_good_lines():
    assert reading_parser("24.7") == 24.7
    assert reading_parser("24") == 24.0
    assert reading_parser("0") == 0.0
    assert reading_parser("-5.2") == -5.2
    assert reading_parser(".97") == 0.97

def test_reading_parser_bad_lines():
    assert reading_parser("abc") is None
    assert reading_parser("-") is None
    assert reading_parser("") is None
    assert reading_parser(" ") is None
    assert reading_parser("   ") is None

def test_reading_parser_double():
    assert reading_parser("24.7.3") is None
    assert reading_parser("..") is None
    assert reading_parser("1.2.3") is None

def test_reading_parser_whitespace():
    assert reading_parser("  24.7  ") == 24.7
    assert reading_parser("\t24.7\n") == 24.7
    assert reading_parser("   -5.2   ") == -5.2

def test_reading_parser_nan_inf():
    assert reading_parser("nan") is None
    assert reading_parser("NaN") is None
    assert reading_parser("inf") is None
    assert reading_parser("-inf") is None