numbers = []

while True:
    value = input("Enter a number or a blank space(to stop): ")
    if value == " ":
       break
    numbers.append(float(value))

average = sum(numbers)/len(numbers)
print("The average value", average, "is: ")

if average < numbers:
    print("These are the numbers less than the average: ")
else:
    print("These are the numbers more than the average: ")



