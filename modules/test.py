# collections module: Counter and defaultdict (list/int/set/str factories,
# and a custom lambda factory for missing-key fallbacks), plus a quick
# look at json, enum, and sqlite3.

from collections import Counter, defaultdict, deque, namedtuple

# Counter: counts occurrences of each item in an iterable
unique = Counter("bananas")
print(unique)

print("   ")

# defaultdict(list): group values by key without checking for the key first
items: list[tuples[str, int]] = [('a', 1), ('b', 3),('c', 4), ('a', 6), ('a', 11), ('b', 9)]

dd: defaultdict[str, list] = defaultdict(list)

for k, v in items:
    dd[k].append(v)

print(dd)
print("normal dictionary -> ", dict(dd))

print("   ")

dd = defaultdict(list)
print(dd)
dd["a"].append(1)
print(dd)

print("   ")

# defaultdict(int): tally counts per key, starting each new key at 0

d: defaultdict[str, int] = defaultdict(int)

message:str = 'Hello there'

for char in message:
    d[char] += 1

print(d)

# Counter does the same tally in one call -- no loop needed
print(dict(Counter(message)))


# defaultdict(set): collect unique values per key (dedupes automatically)

ds: defaultdict[str, set] = defaultdict(set)

for k, v in items:
    ds[k].add(v)

print(ds)


# defaultdict(str): default factory doesn't have to build a container --
# here it's just the empty string, overwritten per key below

dss: defaultdict[str, str] = defaultdict(str)
list_of_string = ["Apple", "Banana", "Calamansi", "Watemelon"]

for string in list_of_string:
    dss[string] = f"{string.upper()}"

print(dss)


# defaultdict with a custom factory: a lambda instead of a type, so a
# missing key returns a placeholder instead of raising KeyError

dm: defaultdict[str, str] = defaultdict(lambda: '<missing>')

dm['a'] = 'Apple'
dm['b'] = 'Mango'

print(dm['c'])

print("   ")



# json: convert between Python dicts/lists and JSON text
import json

data = {"name": "Ama", "tags": ["a", "b"], "n": None, "ok": True}

print(json.dumps(data))

print(json.loads('{"a": [1, 2.5, null, true]}'))


print("   ")

# enum: named constants

from enum import Enum

class Color(Enum):
    RED = 1
    GREEN = 2

print(Color.RED)          # Color.RED
print(Color(2))           # Color.GREEN
print(Color["RED"].value) # 1
print([c.name for c in Color])  # ['RED', 'GREEN']


# sqlite3: a small database, built in

import sqlite3

con = sqlite3.connect(":memory:")      # or a file name like "app.db"
con.execute("create table u(id integer, n text)")
con.execute("insert into u values (?, ?)", (1, "Ama"))
print(con.execute("select * from u").fetchall())     # [(1, 'Ama')]



