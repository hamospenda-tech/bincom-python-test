def search(numbers, target, index=0):
    if index == len(numbers):
        return -1
    if numbers[index] == target:
        return index
    return search(numbers, target, index + 1)

numbers = [4, 8, 15, 16, 23, 42]
target = int(input("Number to find: "))
print(search(numbers, target))