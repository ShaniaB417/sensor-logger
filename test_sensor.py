# Test file for sensor.py 

from sensor import count_readings, avg_readings, highest_reading, count_above 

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