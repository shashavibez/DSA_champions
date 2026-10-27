def list_sum(numbers):
    sum = 0
    for num in numbers:
        sum += num
    return sum

print(list_sum([2, 4, 6, 8]))
print(list_sum([-5, 10, -2]))
print(list_sum([]))
