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

#Return the largest reading.If the list is empty, return None.
def highest_reading(values):
  if not values:
    return None
  highest = values[0]
  for value in values:
    if value > highest:
      highest = value
  return highest

#Return how many readings are strictly greater than threshold
def count_above(values, threshold): 
   count = 0 
   for value in values: 
       if value > threshold: 
           count += 1 
   return count 

#parser for readings. In: a string (a line from the Arduino). Out: a number if the line converts, otherwise None.
#Bad lines: "abc", "-", "" and whitespace-only like " ".
#Good lines: "24.7", "24", "0", "-5.2", ".97".
#check for nan and inf 

def reading_parser(readings): 
    readings = readings.strip() 
    if readings == "":
        return None 
    if readings.lower() == "nan" or readings == "inf" or readings == "-inf":
        return None
    try: 
        return float(readings) 
    except ValueError: 
        return None
    
    
    
      

   



           
    
   
           
          
          








#print(count_readings(readings))
#print(avg_readings(readings))
#print(highest_reading(readings)) 
#print(count_above(readings, 600))  
#print(count_above(readings, 645)) 
#print(reading_parser("24.7"))
#print(reading_parser("nan"))
   




