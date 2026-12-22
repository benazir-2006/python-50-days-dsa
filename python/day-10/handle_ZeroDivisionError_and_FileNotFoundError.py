try:
    with open("numbers.txt", "r", encoding = "utf-8") as f:
        numbers = [float(line.strip()) for line in f if line.strip()]
    average = sum(numbers)/len(numbers)
    print("average:", average)
except FileNotFoundError:
    print("Error: file not found")
except ZeroDivisionError:
    print("Error: file is empty, cannot calculate average")
    
