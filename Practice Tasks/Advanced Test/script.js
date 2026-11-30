// Advanced Python Check: fill in the blanks
//
// Every question shows code with gaps (⟨0⟩, ⟨1⟩, ...) and the output the finished
// code must produce. The student drags words from a word bank into the gaps.
//
//   code:     Python code. Gaps are written ⟨n⟩.
//   output:   what the finished code prints.
//   blanks:   one array per gap with every accepted answer. The first one goes in
//             the word bank and is shown as the solution.
//   distractors: wrong words added to the word bank (bank = 5 words in total).
//
// Answers are compared with all whitespace removed and " treated the same as '.
//
// Questions with type: "mc" have a single gap ⟨0⟩ and use `options` (code
// choices) plus `answer` (the index of the correct option) instead of `blanks`.
//
// Python code lives in JS template literals, so "\n" is written "\\n".

const TOPICS = {
  strings: "Strings & formatting",
  lists: "Lists & tuples",
  dicts: "Dictionaries & sets",
  loops: "Loops",
  funcs: "Functions & files",
};

const QUESTIONS = [
  // ---------------- Strings & formatting ----------------
  {
    topic: "strings",
    prompt: "Fill in the string method that gives this output.",
    code: `print("Qty".⟨0⟩(6) + "|")`,
    output: "   Qty|",
    showSpaces: true,
    blanks: [["rjust"]],
    distractors: ["ljust", "center", "lower", "zfill"],
    explain: `rjust(6) makes the field 6 characters wide and pushes the text to the right, so 3 spaces go in front of "Qty".`,
  },
  {
    topic: "strings",
    prompt: "Fill in the method call, including the width.",
    code: `print("[" + "STOCK".⟨0⟩ + "]")`,
    output: "[   STOCK   ]",
    showSpaces: true,
    blanks: [["center(11)"]],
    distractors: ["center(13)", "center(5)", "rjust(11)", "ljust(11)"],
    explain: `"STOCK" is 5 characters, and there are 3 spaces on each side, so the field is 11 wide. center(11) puts the text in the middle.`,
  },
  {
    topic: "strings",
    prompt: "Complete the f-strings so both numbers have exactly two decimals.",
    code: `price = 7.5
qty = 4
print(f"Price: {price⟨0⟩}")
print(f"Total: {⟨1⟩:.2f}")`,
    output: "Price: 7.50\nTotal: 30.00",
    blanks: [[":.2f"], ["price * qty", "qty * price"]],
    distractors: [":.1f", "price + qty", "qty / price"],
    explain: `:.2f after a value in an f-string formats it with exactly two decimals, so 7.5 becomes 7.50. You can also put a calculation such as price * qty inside the braces.`,
  },
  {
    topic: "strings",
    prompt: "Complete money() so it returns a dollar sign followed by the amount with two decimals.",
    code: `def money(value):
    return ⟨0⟩ + f"{value⟨1⟩}"

print(money(22))
print(money(7.5))`,
    output: "$22.00\n$7.50",
    blanks: [['"$"'], [":.2f"]],
    distractors: [":.1f", '"%"', ":.0f"],
    explain: `"$" is just a normal string, joined with + to the formatted number. f"{value:.2f}" gives the number with two decimals, so 22 becomes 22.00. A function like this is reusable: every row in the report can call money().`,
  },
  {
    topic: "strings", type: "mc",
    prompt: "Which code goes in the gap to make the total line?",
    code: `def money(value):
    return "$" + f"{value:.2f}"

total = 22
print("Total".ljust(10) + ⟨0⟩)`,
    output: "Total       $22.00",
    showSpaces: true,
    options: [
      'money(total).ljust(8)',
      '"$" + str(total).rjust(8)',
      'str(total).rjust(8)',
      'money(total).rjust(8)',
    ],
    answer: 3,
    explain: `money(total) gives "$22.00", and rjust(8) pushes it to the right of an 8-wide field. With ljust the amount sits right next to "Total". In "$" + str(total).rjust(8), only the number is padded, so the "$" ends up far away from it, and there are no decimals either.`,
  },
  {
    topic: "strings",
    prompt: "This is the row from the invoice tasks. Fill in the three gaps.",
    code: `def money(value):
    return "$" + f"{value:.2f}"

rows = [("cable", 3, 4.5), ("hub", 1, 19.99)]
for name, qty, price in rows:
    print(name.⟨0⟩(8) + ⟨1⟩.rjust(4) + money(qty * price).⟨2⟩(10))`,
    output: "cable      3    $13.50\nhub        1    $19.99",
    showSpaces: true,
    blanks: [["ljust"], ["str(qty)"], ["rjust"]],
    distractors: ["center", "qty"],
    explain: `The names line up on the left, so use ljust. qty is an int, and ljust/rjust only work on strings, so you need str(qty) first. The money column lines up on the right, so use rjust.`,
  },
  {
    topic: "strings",
    prompt: "Make a reusable row function and border. Fill in the gaps.",
    code: `def border():
    print("-" * ⟨0⟩)

def row(a, b):
    print(a.⟨1⟩(10) + b.⟨2⟩(6))

border()
row("Item", "Qty")
border()
row("pen", "3")
row("glue", "12")`,
    output: "----------------\nItem         Qty\n----------------\npen            3\nglue          12",
    showSpaces: true,
    blanks: [["16"], ["ljust"], ["rjust"]],
    distractors: ["10", "center"],
    explain: `10 + 6 = 16, so the border is 16 characters. The left column lines up on the left (ljust) and the numbers line up on the right (rjust). The heading uses the same row() function, which is why it lines up with the data.`,
  },

  // ---------------- Lists & tuples ----------------
  {
    topic: "lists",
    prompt: "Remove duplicates but keep the original order.",
    code: `nums = [5, 2, 5, 8, 2, 1]
unique = []
for n in nums:
    if n ⟨0⟩ unique:
        unique.⟨1⟩(n)
print(unique)`,
    output: "[5, 2, 8, 1]",
    blanks: [["not in"], ["append"]],
    distractors: ["in", "remove", "insert"],
    explain: `Add a number only if it isn't already in the new list. The first occurrence wins, so the order stays the same.`,
  },
  {
    topic: "lists", type: "mc",
    prompt: "Move the last two values to the front. Which expression goes in the gap?",
    code: `items = [1, 2, 3, 4, 5]
rotated = ⟨0⟩
print(rotated)
print(items)`,
    output: "[4, 5, 1, 2, 3]\n[1, 2, 3, 4, 5]",
    options: [
      "items[2:] + items[:2]",
      "items[-2:] + items[:-2]",
      "items[:-2] + items[-2:]",
      "items[-2:] + items[:2]",
    ],
    answer: 1,
    explain: `items[-2:] is the last two values and items[:-2] is everything except the last two. Slicing makes new lists, so the original list doesn't change.`,
  },
  {
    topic: "lists",
    prompt: "Flatten the shelves into one list using nested loops.",
    code: `shelves = [["a", "b"], [], ["c"]]
flat = []
for shelf in shelves:
    for item in ⟨0⟩:
        flat.⟨1⟩(⟨2⟩)
print(flat)`,
    output: "['a', 'b', 'c']",
    blanks: [["shelf"], ["append"], ["item"]],
    distractors: ["shelves", "remove"],
    explain: `The outer loop goes through each shelf (each inner list), and the inner loop goes through the items on that shelf. Appending each item one by one gives a single flat list. An empty shelf just runs the inner loop zero times. Appending shelf instead of item would give [['a', 'b'], [], ['c']].`,
  },
  {
    topic: "lists",
    prompt: "Find the FIRST record with the lowest price. Fill in the comparison operator.",
    code: `records = [("tape", 7), ("pen", 4), ("glue", 4)]
lowest = records[0]
for record in records:
    if record[1] ⟨0⟩ lowest[1]:
        lowest = record
print(lowest)`,
    output: "('pen', 4)",
    blanks: [["<"]],
    distractors: ["<=", ">", ">=", "=="],
    explain: `With a strict <, a later record with the same price does NOT replace the earlier one, so you keep the first cheapest. <= would give ('glue', 4).`,
  },
  {
    topic: "lists",
    prompt: "Pair each name with the score at the same position.",
    code: `names = ("Ana", "Bo", "Kim")
scores = (8, 6, 9)
pairs = []
for i in range(⟨0⟩):
    pairs.append((names[i], ⟨1⟩))
print(pairs)`,
    output: "[('Ana', 8), ('Bo', 6), ('Kim', 9)]",
    blanks: [
      ["len(names)", "len(scores)", "0, len(names)", "0, len(scores)", "3"],
      ["scores[i]"],
    ],
    distractors: ["names", "scores", "i"],
    explain: `range(len(names)) gives the positions 0, 1 and 2. The same index i is used in both tuples, so names[i] is paired with scores[i]. The double brackets in append((…)) add one tuple per loop.`,
  },
  {
    topic: "lists",
    prompt: "Return None for an empty sequence, otherwise a (min, max) tuple.",
    code: `def score_range(scores):
    if ⟨0⟩:
        return None
    low = scores[0]
    high = scores[0]
    for score in scores:
        if score < low:
            low = score
        if score ⟨1⟩ high:
            high = score
    return ⟨2⟩

print(score_range((4, 9, 2, 7)))
print(score_range(()))`,
    output: "(2, 9)\nNone",
    blanks: [
      ["len(scores) == 0", "not scores", "len(scores) < 1", "scores == ()"],
      [">"],
      ["(low, high)", "low, high"],
    ],
    distractors: ["<", "(high, low)"],
    explain: `Check for an empty tuple first, because scores[0] would crash on (). Start low and high at the first value, then let the loop replace them whenever it finds something smaller or bigger. Returning (low, high) gives back a tuple.`,
  },

  // ---------------- Dictionaries & sets ----------------
  {
    topic: "dicts",
    prompt: "Merge quantities. New keys should start from 0.",
    code: `a = {"pen": 1, "tape": 4}
b = {"glue": 2, "pen": 5}
merged = dict(a)
for key, value in b.items():
    merged[key] = merged.⟨0⟩ + value
print(merged)`,
    output: "{'pen': 6, 'tape': 4, 'glue': 2}",
    blanks: [["get(key, 0)"]],
    distractors: ["get(key)", "get(value, 0)", "keys()", "get(0, key)"],
    explain: `get(key, 0) returns the current value, or 0 if the key doesn't exist yet. merged[key] on its own would crash with a KeyError for "glue".`,
  },
  {
    topic: "dicts",
    prompt: "Invert the dictionary: colour → list of names.",
    code: `colours = {"Ana": "green", "Bo": "red", "Kim": "green", "Li": "red"}
by_colour = {}
for name, colour in colours.⟨0⟩:
    if colour not in by_colour:
        by_colour[colour] = ⟨1⟩
    by_colour[colour].append(name)
print(by_colour)`,
    output: "{'green': ['Ana', 'Kim'], 'red': ['Bo', 'Li']}",
    blanks: [["items()"], ["[]", "list()"]],
    distractors: ["values()", "keys()", "[name]"],
    explain: `.items() gives you (key, value) pairs to unpack. Create an empty list the first time a colour shows up, then append to it. If you wrote [name] every time, it would overwrite the earlier names.`,
  },
  {
    topic: "dicts", type: "mc",
    prompt: "Total value of nested product dictionaries. Which loop header goes in the gap?",
    code: `products = {"pen": {"price": 4, "quantity": 5},
            "ink": {"price": 15, "quantity": 2}}
total = 0
⟨0⟩
    total += info["price"] * info["quantity"]
print(f"Total: {total}")`,
    output: "Total: 50",
    options: [
      "for info in products:",
      "for info in products.keys():",
      "for info in products.items():",
      "for info in products.values():",
    ],
    answer: 3,
    explain: `info has to be the inner dictionary, so loop over .values(). Looping over products directly (or over .keys()) gives "pen", and "pen"["price"] raises a TypeError. .items() gives (key, value) tuples, which can't be indexed with "price" either.`,
  },
  {
    topic: "dicts",
    prompt: "Fill in the set operators.",
    code: `required = {"Python", "Safety", "Excel"}
actual = {"Excel", "Linux", "Git"}
print(sorted(required ⟨0⟩ actual))
print(sorted(actual ⟨1⟩ required))
print(sorted(required ⟨2⟩ actual))`,
    output: "['Python', 'Safety']\n['Git', 'Linux']\n['Excel']",
    blanks: [["-"], ["-"], ["&"]],
    distractors: ["|", "+"],
    explain: `A - B keeps what is in A but not in B (missing or extra). A & B keeps what is in both. sorted() turns the set into an ordered list.`,
  },
  {
    topic: "dicts",
    prompt: "Find the skills common to ALL three sets.",
    code: `A = {"Python", "Excel", "Safety"}
B = {"Python", "Safety"}
C = {"Python", "Excel"}
print(sorted(A ⟨0⟩ B ⟨1⟩ C))`,
    output: "['Python']",
    blanks: [["&"], ["&"]],
    distractors: ["|", "-", "+"],
    explain: `& (intersection) keeps only what every set has in common. | would combine all the skills instead.`,
  },
  {
    topic: "dicts",
    prompt: "Count unique visitors. Clean each name before adding it.",
    code: `visitors = [" ana", "ANA ", "bo", "Bo", " kim lee "]
unique = ⟨0⟩
for v in visitors:
    unique.add(v.⟨1⟩)
print(f"Count: {len(unique)}")
print(sorted(unique))`,
    output: "Count: 3\n['Ana', 'Bo', 'Kim Lee']",
    blanks: [["set()"], ["strip().title()", "title().strip()"]],
    distractors: ["{}", "[]", "strip().lower()"],
    explain: `{} makes an empty DICTIONARY, not a set, so you need set(). strip() removes the outer spaces and title() capitalises each word.`,
  },

  // ---------------- Loops ----------------
  {
    topic: "loops", type: "mc",
    prompt: `Find every index of "pen". Which loop header goes in the gap?`,
    code: `words = ["tape", "pen", "pen", "glue", "pen"]
positions = []
⟨0⟩
    if words[i] == "pen":
        positions.append(i)
print(positions)`,
    output: "[1, 2, 4]",
    options: [
      "for i in words:",
      "for i in range(len(words)):",
      "for i in range(1, len(words) + 1):",
      "for i in len(words):",
    ],
    answer: 1,
    explain: `You need the indexes 0 to 4, and range(len(words)) gives exactly those. "for i in words" gives the words themselves, so words["tape"] crashes. range(1, len + 1) goes one past the end, and you can't loop over the int len(words).`,
  },
  {
    topic: "loops",
    prompt: "Find the longest streak of 1s.",
    code: `data = [1, 0, 1, 1, 0, 1, 1, 1, 1]
best = 0
current = 0
for d in data:
    if d == 1:
        current += 1
        if current > best:
            best = ⟨0⟩
    else:
        current = ⟨1⟩
print(best)`,
    output: "4",
    blanks: [["current"], ["0"]],
    distractors: ["best", "1", "-1"],
    explain: `best is updated while counting, so a streak at the very end still counts. A 0 resets the streak.`,
  },
  {
    topic: "loops", type: "mc",
    prompt: "Print only the FIRST item that appears a second time. Which keyword goes in the gap?",
    code: `items = ["cap", "ink", "pen", "ink", "cap"]
seen = []
found = False
for item in items:
    if item in seen:
        print(item)
        found = True
        ⟨0⟩
    seen.append(item)
if not found:
    print("No repeats")`,
    output: "ink",
    options: ["continue", 'print("No repeats")', "break", "found = False"],
    answer: 2,
    explain: `break stops the loop right away. continue skips to the next item, so the loop keeps going and "cap" is printed too. The other two options don't stop the loop either.`,
  },
  {
    topic: "loops",
    prompt: "Make a 3-by-3 multiplication grid.",
    code: `for row in range(1, 4):
    line = ""
    for col in ⟨0⟩:
        line += str(⟨1⟩) + " "
    print(line.strip())`,
    output: "1 2 3\n2 4 6\n3 6 9",
    blanks: [["range(1, 4)"], ["row * col", "col * row"]],
    distractors: ["range(3)", "range(1, 3)", "row + col"],
    explain: `range(1, 4) gives 1, 2, 3, because the end value is not included. The inner loop builds one line and strip() removes the trailing space.`,
  },
  {
    topic: "loops",
    prompt: "Check whether a list is in non-decreasing order. Equal neighbours are allowed.",
    code: `def is_sorted(nums):
    for i in range(⟨0⟩):
        if nums[i] ⟨1⟩ nums[i + 1]:
            return False
    return True

print(is_sorted([3, 3, 5, 4, 9]))
print(is_sorted([2, 4, 4, 7]))`,
    output: "False\nTrue",
    blanks: [["len(nums) - 1"], [">"]],
    distractors: ["len(nums)", ">=", "<"],
    explain: `Stop one before the end, otherwise nums[i + 1] goes out of range. Use > rather than >=, because equal neighbours (4, 4) are allowed.`,
  },

  // ---------------- Functions & files ----------------
  {
    topic: "funcs",
    prompt: "Validate CSV rows: exactly two fields, a non-empty item, and a whole number ≥ 0.",
    code: `def is_whole_number(text):
    if text == "":
        return False
    for ch in text:
        if ch ⟨0⟩ "0123456789":
            return False
    return True

def is_valid(row):
    parts = row.strip().split(⟨1⟩)
    if len(parts) != ⟨2⟩:
        return False
    item, qty = parts
    return item.strip() != "" and is_whole_number(qty.strip())

rows = ["pen,3", ",4", "tape,-2", "glue,2,1", "ink, 7", "cap,0", "cup,3.5"]
valid = 0
units = 0
for row in rows:
    if is_valid(row):
        valid += 1
        units += int(row.split(",")[1])
print(f"Valid items: {valid}")
print(f"Total units: {units}")
print(f"Invalid rows: {len(rows) - valid}")`,
    output: "Valid items: 3\nTotal units: 10\nInvalid rows: 4",
    blanks: [["not in"], ['","'], ["2"]],
    distractors: ["in", '";"'],
    explain: `is_whole_number checks every character. "-" and "." are not in "0123456789", so "-2" and "3.5" are rejected, and so is an empty string. That means invalid quantities are skipped and counted, never silently treated as 0. split(",") must give exactly 2 fields, so "glue,2,1" is rejected too.`,
  },
  {
    topic: "funcs",
    prompt: "Turn the lines into a low-stock list (quantity below 4). Skip the header.",
    code: `lines = ["item,quantity\\n", "pen,3\\n", "paper,5\\n", "tape,2\\n"]   # the lines read from stock.csv
selected = []
for line in lines[⟨0⟩]:
    item, qty = line.strip().split(",")
    if ⟨1⟩ < 4:
        selected.append(item)
print(f"Selected: {len(selected)}")
print(selected)`,
    output: "Selected: 2\n['pen', 'tape']",
    blanks: [["1:"], ["int(qty)"]],
    distractors: [":1", "qty", "0:"],
    explain: `lines[1:] skips the header line. Everything read from a file is text, so you need int(qty) before you can compare it with 4.`,
  },
  {
    topic: "funcs",
    prompt: `Follow the file rules: if the output file already exists, print "File already exists". Otherwise create it with exclusive creation. Fill in the check, the mode and the line ending.`,
    code: `import os
from pathlib import Path

filename = "challenge37_low_stock.csv"
header = "item,quantity"
rows = [("pen", 3), ("tape", 2)]

if ⟨0⟩:
    print("File already exists")
else:
    with open(filename, ⟨1⟩) as f:
        f.write(header + ⟨2⟩)
        for item, qty in rows:
            f.write(f"{item},{qty}\\n")
    print(f"Selected: {len(rows)}")

with open(filename) as f:
    print(f.read())`,
    output: "Selected: 2\nitem,quantity\npen,3\ntape,2",
    blanks: [
      ["os.path.exists(filename)", "os.path.isfile(filename)", "Path(filename).exists()", "Path(filename).is_file()"],
      ['"x"'],
      ['"\\n"'],
    ],
    distractors: ['"r"', "filename"],
    explain: `Check first with os.path.exists() (or Path(...).exists()) so you never overwrite anything. Mode "x" is exclusive creation: it only creates a new file. "w" would silently replace an old file, and "a" would add the rows again. write() doesn't add a newline by itself, so you have to add "\\n" after the header.`,
  },
  {
    topic: "funcs", type: "mc",
    prompt: "Rank by average, highest first. Ties go alphabetically by name. Which line goes in the gap?",
    code: `scores = {"Eli": [6, 8], "Ana": [9, 5], "Max": [10, 6]}

def average(nums):
    return sum(nums) / len(nums)

ranked = []
for name in scores:
    ⟨0⟩
for value, name in sorted(ranked):
    print(f"{name}: {average(scores[name]):.1f}")`,
    output: "Max: 8.0\nAna: 7.0\nEli: 7.0",
    options: [
      "ranked.append((average(scores[name]), name))",
      "ranked.append((name, -average(scores[name])))",
      "ranked.append((-average(scores[name]), name))",
      "ranked.append(-average(scores[name]))",
    ],
    answer: 2,
    explain: `sorted() compares tuples by the first item, and only looks at the second item when there's a tie. A negative average puts the highest average first (-8.0 is smaller than -7.0), and the name breaks ties from A to Z. With the plain average, the lowest comes first. With the name first, the list is just sorted alphabetically. Without a tuple, "for value, name in ..." can't unpack the values and crashes.`,
  },
  {
    topic: "funcs",
    prompt: "Count open tickets per person.",
    code: `tickets = [("Kim", "open"), ("Ana", "closed"), ("Kim", "open"),
           ("Bo", "open"), ("Ana", "open")]

def open_counts(tickets):
    counts = {}
    for person, status in tickets:
        if status == "open":
            counts[person] = ⟨0⟩
    return counts

counts = open_counts(tickets)
for person in sorted(counts):
    print(f"{person}: {counts[person]}")
print(f"Total open: {⟨1⟩}")`,
    output: "Ana: 1\nBo: 1\nKim: 2\nTotal open: 4",
    blanks: [
      ["counts.get(person, 0) + 1", "1 + counts.get(person, 0)"],
      ["sum(counts.values())"],
    ],
    distractors: ["counts.get(person) + 1", "len(counts)", "counts[person] + 1"],
    explain: `get(person, 0) + 1 counts up and starts new people at 0. sum(counts.values()) adds up all the counts.`,
  },
  {
    topic: "funcs", type: "mc",
    prompt: "Clean up what the user typed so the search finds the product. What goes after product.?",
    code: `totals = {"pen": 7, "tape": 2}
product = "  Tape "          # what the user typed at input("Product: ")
key = product.⟨0⟩
if key in totals:
    print(f"Quantity: {totals[key]}")
else:
    print("Not found")`,
    output: "Quantity: 2",
    options: ["lower()", "strip()", "title().strip()", "strip().lower()"],
    answer: 3,
    explain: `You need to remove the spaces (strip) AND make it lowercase (lower). Doing only one of them still won't match "tape".`,
  },
  {
    topic: "funcs",
    prompt: "Make the order summary with helper functions.",
    code: `def money(value):
    return "$" + f"{value:.2f}"

def line_value(qty, price):
    return ⟨0⟩

order = [("pen", 2, 5), ("paper", 1, 12)]
total = 0
for name, qty, price in order:
    value = line_value(qty, price)
    total ⟨1⟩ value
    print(name.ljust(10) + money(value).rjust(8))
print("-" * 18)
print("Total".ljust(10) + money(total).rjust(8))`,
    output: "pen         $10.00\npaper       $12.00\n------------------\nTotal       $22.00",
    showSpaces: true,
    blanks: [["qty * price", "price * qty"], ["+="]],
    distractors: ["=", "qty + price", "-="],
    explain: `The function returns the value for one line. += adds each line to the running total. If you used = instead, total would only hold the last line.`,
  },
  {
    topic: "funcs",
    prompt: "Find the missing training for each person, and count the people who have everything.",
    code: `required = {"Git", "Python", "Safety"}
staff = {"Bo": ["Python"],
         "Ana": ["Git", "Python", "Safety", "Excel"],
         "Kim": ["Safety", "Git"]}

def missing_skills(skills):
    return sorted(required ⟨0⟩ set(skills))

complete = 0
for name in sorted(staff):
    missing = missing_skills(staff[name])
    print(f"{name}: {missing}")
    if ⟨1⟩:
        complete += 1
print(f"Complete: {complete}")`,
    output: "Ana: []\nBo: ['Git', 'Safety']\nKim: ['Python']\nComplete: 1",
    blanks: [["-"], ["not missing", "missing == []", "len(missing) == 0"]],
    distractors: ["&", "missing", "|"],
    explain: `required - set(skills) gives the required skills the person doesn't have, and extra skills like "Excel" are ignored. An empty list is falsy, so "not missing" is True only for Ana.`,
  },
];

// ---------------- Rendering ----------------

const STORAGE_KEY = "advanced-python-check-v3";
const BLANK = /⟨(\d+)⟩/g;
const form = document.getElementById("quiz");
const resultsEl = document.getElementById("results");
const progressText = document.getElementById("progressText");
const progressFill = document.getElementById("progressFill");
let submitted = false;
let checked = new Set(); // questions that have been checked (and locked)
let placed = emptyPlacements(); // for each fill question: the chip index placed in each gap, or null

function emptyPlacements() {
  return QUESTIONS.map((q) => (q.type === "mc" ? null : q.blanks.map(() => null)));
}

function escapeHtml(text) {
  return text.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

// Show terminal output with the spaces made visible.
function visibleSpaces(text) {
  return escapeHtml(text).replace(/ /g, '<span class="sp">·</span>');
}

// The word bank: the correct words plus the distractors, shuffled in a fixed
// order (the same every time the page loads).
const banks = QUESTIONS.map((q, i) => {
  if (q.type === "mc") return null;
  const words = q.blanks.map((b) => b[0]).concat(q.distractors || []);
  let seed = (i + 1) * 7919;
  const rand = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  for (let k = words.length - 1; k > 0; k--) {
    const j = Math.floor(rand() * (k + 1));
    [words[k], words[j]] = [words[j], words[k]];
  }
  return words;
});

// Turn the code into HTML with a drop zone for each gap.
function codeWithGaps(q, i) {
  if (q.type === "mc") return escapeHtml(q.code).replace(BLANK, '<span class="gap">?</span>');
  const width = Math.max(...banks[i].map((w) => w.length)) + 2;
  return escapeHtml(q.code).replace(BLANK, (_, n) =>
    `<span class="drop" data-q="${i}" data-b="${n}" tabindex="0" role="button" aria-label="Gap ${Number(n) + 1}" style="min-width:${width}ch"></span>`);
}

// The code with every gap filled in with the correct answer.
function solutionHtml(q) {
  if (q.type === "mc") return escapeHtml(q.code).replace(BLANK, `<mark>${escapeHtml(q.options[q.answer])}</mark>`);
  return escapeHtml(q.code).replace(BLANK, (_, n) => `<mark>${escapeHtml(q.blanks[n][0])}</mark>`);
}

function render() {
  let lastTopic = null;
  let html = "";
  QUESTIONS.forEach((q, i) => {
    if (q.topic !== lastTopic) {
      const count = QUESTIONS.filter((x) => x.topic === q.topic).length;
      html += `<h2 class="topic-heading">${TOPICS[q.topic]} <small>${count} questions</small></h2>`;
      lastTopic = q.topic;
    }
    const isMc = q.type === "mc";
    const tag = isMc ? "Multiple choice" : `Drag ${q.blanks.length} ${q.blanks.length === 1 ? "word" : "words"}`;
    const answerArea = isMc
      ? `<div class="options">${q.options
          .map((opt, j) => `<label class="option"><input type="radio" name="q${i}" value="${j}"><code>${escapeHtml(opt)}</code></label>`)
          .join("")}</div>`
      : `<div class="bank-label">Word bank: drag a word into a gap, or click it.</div>
         <div class="bank" data-q="${i}">${banks[i]
           .map((w, c) => `<button type="button" class="chip" draggable="true" data-q="${i}" data-c="${c}">${escapeHtml(w)}</button>`)
           .join("")}</div>
         <button type="button" class="btn check-btn" data-q="${i}">Check answer</button>`;
    html += `<article class="question" id="q${i}">
      <div class="q-head">
        <span class="q-num">${i + 1}.</span>
        <span class="q-tag${isMc ? " mc" : ""}">${tag}</span>
      </div>
      <p class="q-prompt">${escapeHtml(q.prompt)}</p>
      <pre class="code">${codeWithGaps(q, i)}</pre>
      <div class="target-label">The finished code prints:</div>
      <pre class="target">${q.showSpaces ? visibleSpaces(q.output) : escapeHtml(q.output)}</pre>
      ${answerArea}
      <div class="feedback" hidden></div>
    </article>`;
  });
  form.innerHTML = html;
}

// Show the current placement of chips for one question.
function drawPlacements(i) {
  const card = document.getElementById(`q${i}`);
  const used = new Set(placed[i].filter((c) => c !== null));
  card.querySelectorAll(".drop").forEach((gap) => {
    const c = placed[i][gap.dataset.b];
    gap.textContent = c === null ? "" : banks[i][c];
    gap.classList.toggle("filled", c !== null);
    gap.draggable = c !== null && !checked.has(i);
  });
  card.querySelectorAll(".chip").forEach((chip) => {
    chip.classList.toggle("used", used.has(Number(chip.dataset.c)));
  });
  const btn = card.querySelector(".check-btn");
  if (btn) btn.textContent = "Check answer";
}

// ---------------- Moving chips ----------------

// Put chip c into gap b. A chip that was already in that gap goes back to the
// bank, or swaps places if the new chip came from another gap.
function placeChip(i, c, b) {
  if (checked.has(i)) return;
  const from = placed[i].indexOf(c);
  const old = placed[i][b];
  if (from !== -1) placed[i][from] = from !== b ? old : null;
  placed[i][b] = c;
  drawPlacements(i);
  saveState();
}

function removeFromGap(i, b) {
  if (checked.has(i)) return;
  placed[i][b] = null;
  drawPlacements(i);
  saveState();
}

let dragging = null; // { q, c }

form.addEventListener("dragstart", (e) => {
  const chip = e.target.closest(".chip");
  const gap = e.target.closest(".drop.filled");
  if (chip && !chip.classList.contains("used")) {
    dragging = { q: Number(chip.dataset.q), c: Number(chip.dataset.c) };
  } else if (gap) {
    const q = Number(gap.dataset.q);
    dragging = { q, c: placed[q][gap.dataset.b] };
  } else {
    e.preventDefault();
    return;
  }
  if (checked.has(dragging.q)) {
    dragging = null;
    e.preventDefault();
    return;
  }
  e.dataTransfer.effectAllowed = "move";
  e.dataTransfer.setData("text/plain", banks[dragging.q][dragging.c]);
  (chip || gap).classList.add("dragging");
});

form.addEventListener("dragend", (e) => {
  dragging = null;
  form.querySelectorAll(".dragging, .over").forEach((el) => el.classList.remove("dragging", "over"));
});

// Only gaps and the bank of the same question accept a drop.
function dropTarget(e) {
  if (!dragging) return null;
  const target = e.target.closest(".drop, .bank");
  return target && Number(target.dataset.q) === dragging.q ? target : null;
}

form.addEventListener("dragover", (e) => {
  const target = dropTarget(e);
  if (!target) return;
  e.preventDefault();
  e.dataTransfer.dropEffect = "move";
  target.classList.add("over");
});

form.addEventListener("dragleave", (e) => {
  const target = e.target.closest(".drop, .bank");
  if (target && !target.contains(e.relatedTarget)) target.classList.remove("over");
});

form.addEventListener("drop", (e) => {
  const target = dropTarget(e);
  if (!target) return;
  e.preventDefault();
  target.classList.remove("over");
  const { q, c } = dragging;
  if (target.classList.contains("drop")) {
    placeChip(q, c, Number(target.dataset.b));
  } else {
    const from = placed[q].indexOf(c);
    if (from !== -1) removeFromGap(q, from);
  }
});

// ---------------- Answers ----------------

function getAnswers(i) {
  return placed[i].map((c) => (c === null ? "" : banks[i][c]));
}

function getChoice(i) {
  const picked = form.querySelector(`input[name="q${i}"]:checked`);
  return picked ? Number(picked.value) : null;
}

function allGapsFilled(i) {
  return placed[i].every((c) => c !== null);
}

// Spaces don't matter, and "..." is treated the same as '...'.
function normalize(text) {
  return text.replace(/\s+/g, "").replace(/"/g, "'");
}

function blankCorrect(q, n, value) {
  const v = normalize(value);
  return v !== "" && q.blanks[n].some((a) => normalize(a) === v);
}

function isCorrect(i) {
  const q = QUESTIONS[i];
  if (q.type === "mc") return getChoice(i) === q.answer;
  return getAnswers(i).every((v, n) => blankCorrect(q, n, v));
}

function updateProgress() {
  const done = checked.size;
  const correct = [...checked].filter(isCorrect).length;
  progressText.textContent = `${done} / ${QUESTIONS.length} checked · ${correct} correct`;
  progressFill.style.width = `${(done / QUESTIONS.length) * 100}%`;
}

function saveState() {
  try {
    const answers = QUESTIONS.map((q, i) => (q.type === "mc" ? getChoice(i) : placed[i]));
    localStorage.setItem(STORAGE_KEY, JSON.stringify({ answers, submitted, checked: [...checked] }));
  } catch (e) { /* storage unavailable, ignore */ }
}

function loadState() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
    if (!saved || !Array.isArray(saved.answers)) return false;
    saved.answers.forEach((value, i) => {
      const q = QUESTIONS[i];
      if (!q) return;
      if (q.type === "mc") {
        const radio = form.querySelector(`input[name="q${i}"][value="${value}"]`);
        if (radio) radio.checked = true;
      } else if (Array.isArray(value) && value.length === q.blanks.length) {
        placed[i] = value.map((c) => (Number.isInteger(c) && c >= 0 && c < banks[i].length ? c : null));
        drawPlacements(i);
      }
    });
    (saved.checked || []).forEach((i) => { if (QUESTIONS[i]) checkQuestion(i); });
    return saved.submitted;
  } catch (e) {
    return false;
  }
}

// ---------------- Checking ----------------

// Mark one question, show feedback and lock it.
function checkQuestion(i) {
  const q = QUESTIONS[i];
  const ok = isCorrect(i);
  checked.add(i);

  const card = document.getElementById(`q${i}`);
  card.classList.toggle("correct", ok);
  card.classList.toggle("wrong", !ok);
  const fb = card.querySelector(".feedback");
  fb.hidden = false;
  fb.className = `feedback ${ok ? "good" : "bad"}`;

  if (q.type === "mc") {
    const choice = getChoice(i);
    card.querySelectorAll(".option").forEach((opt, j) => {
      opt.querySelector("input").disabled = true;
      opt.classList.toggle("is-answer", j === q.answer);
      opt.classList.toggle("is-wrong-pick", j === choice && !ok);
    });
    let body = `<strong>${ok ? "✓ Correct!" : choice === null ? "Not answered" : "✗ Not quite"}</strong>`;
    if (!ok) body += `Solution:<pre>${solutionHtml(q)}</pre>`;
    body += `<p>${escapeHtml(q.explain)}</p>`;
    fb.innerHTML = body;
    return ok;
  }

  const answers = getAnswers(i);
  drawPlacements(i);
  card.querySelectorAll(".drop").forEach((gap) => {
    const n = Number(gap.dataset.b);
    gap.classList.add(blankCorrect(q, n, answers[n]) ? "drop-good" : "drop-bad");
    gap.removeAttribute("tabindex");
  });
  card.querySelectorAll(".chip").forEach((chip) => { chip.disabled = true; });
  card.querySelector(".bank").classList.add("locked");
  card.querySelector(".check-btn").hidden = true;

  const right = answers.filter((v, n) => blankCorrect(q, n, v)).length;
  let body = `<strong>${ok ? "✓ Correct!" : !answers.some((v) => v) ? "Not answered" : `✗ Not quite (${right} of ${q.blanks.length} gaps right)`}</strong>`;
  if (!ok) body += `Solution:<pre>${solutionHtml(q)}</pre>`;
  body += `<p>${escapeHtml(q.explain)}</p>`;
  fb.innerHTML = body;
  return ok;
}

function grade(scroll = true) {
  submitted = true;
  const perTopic = {};
  let score = 0;

  QUESTIONS.forEach((q, i) => {
    const ok = checkQuestion(i);
    if (ok) score++;
    perTopic[q.topic] = perTopic[q.topic] || { right: 0, total: 0 };
    perTopic[q.topic].total++;
    if (ok) perTopic[q.topic].right++;
  });

  updateProgress();
  showResults(score, perTopic);
  saveState();
  if (scroll) resultsEl.scrollIntoView({ behavior: "smooth", block: "start" });
}

function showResults(score, perTopic) {
  const pct = Math.round((score / QUESTIONS.length) * 100);
  let verdict;
  if (pct >= 90) verdict = "Excellent! You understand the advanced tasks.";
  else if (pct >= 70) verdict = "Good! A few gaps to look at again.";
  else if (pct >= 50) verdict = "Getting there. Redo the advanced tasks in your weakest topics.";
  else verdict = "Go back through the advanced tasks and write the solutions yourself.";

  const rows = Object.keys(TOPICS)
    .filter((t) => perTopic[t])
    .map((t) => {
      const { right, total } = perTopic[t];
      const p = (right / total) * 100;
      const level = p >= 80 ? "high" : p >= 50 ? "ok" : "low";
      return `<div class="topic-row">
        <span>${TOPICS[t]}</span>
        <div class="track"><div class="fill ${level}" style="width:${p}%"></div></div>
        <span>${right}/${total}</span>
      </div>`;
    })
    .join("");

  resultsEl.hidden = false;
  resultsEl.innerHTML = `
    <div class="score-line">
      <span class="score-big">${score} / ${QUESTIONS.length}</span>
      <span class="verdict">${pct}%. ${verdict}</span>
    </div>
    <div class="topic-rows">${rows}</div>
    <p class="review-hint">Red cards show the solution and an explanation. Those are the ones to review.</p>`;
}

function reset() {
  submitted = false;
  checked = new Set();
  placed = emptyPlacements();
  try { localStorage.removeItem(STORAGE_KEY); } catch (e) { /* ignore */ }
  resultsEl.hidden = true;
  render();
  updateProgress();
  window.scrollTo({ top: 0, behavior: "smooth" });
}

// ---------------- Wire up ----------------

render();
const wasSubmitted = loadState();
updateProgress();
if (wasSubmitted) grade(false);

function checkAndAdvance(i) {
  if (checked.has(i)) return;
  checkQuestion(i);
  updateProgress();
  saveState();
  if (checked.size === QUESTIONS.length && !submitted) grade(false);
}

// Multiple choice: checked as soon as an option is picked.
form.addEventListener("change", (e) => {
  if (e.target.type === "radio") checkAndAdvance(Number(e.target.name.slice(1)));
});

form.addEventListener("click", (e) => {
  // Click a chip: put it in the first empty gap.
  const chip = e.target.closest(".chip");
  if (chip) {
    const i = Number(chip.dataset.q);
    const empty = placed[i].indexOf(null);
    if (!chip.classList.contains("used") && empty !== -1) placeChip(i, Number(chip.dataset.c), empty);
    return;
  }
  // Click a filled gap: send its word back to the bank.
  const gap = e.target.closest(".drop.filled");
  if (gap) {
    removeFromGap(Number(gap.dataset.q), Number(gap.dataset.b));
    return;
  }
  const btn = e.target.closest(".check-btn");
  if (btn) {
    const i = Number(btn.dataset.q);
    if (!allGapsFilled(i)) {
      btn.textContent = "Fill every gap first";
      return;
    }
    checkAndAdvance(i);
  }
});

// Enter or Space on a filled gap sends its word back to the bank.
form.addEventListener("keydown", (e) => {
  const gap = e.target.closest(".drop.filled");
  if (!gap || (e.key !== "Enter" && e.key !== " ")) return;
  e.preventDefault();
  removeFromGap(Number(gap.dataset.q), Number(gap.dataset.b));
});

document.getElementById("submitBtn").addEventListener("click", () => {
  const unchecked = QUESTIONS.length - checked.size;
  const btn = document.getElementById("submitBtn");
  if (unchecked > 0 && !btn.dataset.confirm) {
    btn.dataset.confirm = "1";
    btn.textContent = `${unchecked} not checked yet. Click again to finish anyway`;
    return;
  }
  delete btn.dataset.confirm;
  btn.textContent = "Submit test";
  grade();
});
document.getElementById("resetBtn").addEventListener("click", reset);
