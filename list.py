numbers = [1,25,5,8,3,14,40]
largest = numbers[0]
for item in numbers: 
    if item > largest:
        largest = item
print(f'The largest number in list is {largest}.')