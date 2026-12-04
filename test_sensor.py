# Test file for sensor.py 

from sensor import count_readings, avg_readings

def test_count_normal_list(): 
    assert count_readings([512,498,530]) == 3

def test_count_empty_list(): 
    assert count_readings([]) == 0 

def test_avg_normal_list(): 
    assert avg_readings([512,498,530]) == 513.3333333333334

def test_avg_empty_list(): 
    assert avg_readings([]) == 0