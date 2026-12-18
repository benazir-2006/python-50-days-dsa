marks = [78, 45, 92, 28, 65, 34, 88]  
total = 0                             
highest = marks[0]
lowest = marks[0]                     
passed = 0                            
failed = 0                            
for m in marks:                       
    total += m                        
    if m > highest:                   
        highest = m
    if m < lowest:
        lowest = m
    if m >= 35:                       
        passed += 1
    else:                             
        failed += 1
average = total / len(marks)          
print("Total:", total)                
print("Average:", round(average, 2))  
print("Highest:", highest)            
print("Lowest:", lowest)              
print("Passed:", passed)              
print("Failed:", failed)              
