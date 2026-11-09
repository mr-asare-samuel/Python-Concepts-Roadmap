# The Shape
# [expression for item in iterable]

nums = [1, 2, 3, 4, 5, 6]

sqr = [n * n for n in nums]
print(sqr)


print([w.upper() for w in ["ama", "kofi"]])      # ['AMA', 'KOFI']
[len(w) for w in ["ama", "kofi"]]         # [3, 4]
[int(s) for s in "1 2 3".split()]         # [1, 2, 3]


# Filtering with if

[n for n in nums if n % 2 == 0]           # [2, 4, 6]
[c for c in "hello" if c not in "aßeiou"]  # ['h', 'l', 'l']


# if/else goes at the FRONT

print([n if n % 2 == 0 else -n for n in nums])    # [-1, 2, -3, 4, -5, 6]
print(["even" if n % 2 == 0 else "odd" for n in nums])  # ['odd', 'even', 'odd', 'even', 'odd', 'even']
