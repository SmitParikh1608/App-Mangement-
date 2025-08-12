series = [1, 2, 3, 4, 5, 6, 7, 8, 9]
even_count = sum(1 for num in series if num % 2 == 0)
odd_count = sum(1 for num in series if num % 2 != 0)
print("Even count:", even_count, "Odd count:", odd_count)