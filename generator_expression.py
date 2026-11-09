# Generator expressions: like a list comprehension but with () instead of
# [] -- values are produced lazily, one at a time, instead of building the
# whole list in memory up front. Each generator can only be iterated once.

# Error handlining
try:
    number = int(input("Enter a number to count to: "))
except ValueError as e:
    print("Enter an integer value")


numbers = (n for n in range(1, number + 1))

for count in numbers:
    print(count)


print("  ")

with open("text.txt") as file:
    lines = (line.strip() for line in file)
    for message in lines:
        print(message)



grades = [3,4,5,2,1,4,6,7,2,13,5,7,2]

# Even Numbers
Evens = (grade for grade in grades if grade % 2 == 0)
Odds = (grade for grade in grades if grade % 2 != 0)
Squares = (grade * 2 for grade in grades)

Even_Squares = (num * 2 for num in range(1, number + 1) if num % 2 == 0)

for value in Evens:
    print(value)

print(" ")
for value in Odds:
    print(value)

print(" ")
for value in Squares:
    print(value)

print(" ")
for value in Even_Squares:
    print(value)