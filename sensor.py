# Fake readings in a list. Four starter functions. 

readings = [512, 498, 530, 610, 475, 502, 645, 520]

#Return how many readings are in the list
def count_readings(values):
    count = 0 
    for value in values: 
        count += 1
    return count

#return the highest reading in the list 
def avg_readings(values): 
    total = 0 
    count = 0 
    for value in values: 
        total += value 
        count += 1
    if count == 0:
        return 0 
    return total / count




#print(count_readings(readings))
print(avg_readings(readings))
    
   




