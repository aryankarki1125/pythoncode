numbers=[5,2,7,3,4,4,3,5,2,56,43]
numbers.append(20)
print(numbers)
numbers.insert(3,10)
numbers.remove(2)
print(numbers)
numbers.sort()
unique = []
for number in numbers:
    if number not in unique:
        unique.append(number)
print(unique)