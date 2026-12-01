"""
CLUB FINDER

The program asks the user for a school club and checks whether it is in
the list of available clubs. Club names are checked without regard to case.

The program works, but it uses a separate if statement for every club.

TASK:
Refactor the repeated checks.
Keep the program's behavior the same. Using a function is optional.

HINTS:
- Every if statement does the same thing; only the index changes (0 to 4).
- Replace them with one for loop that goes through the clubs list.
- Inside the loop, compare choice with club.lower() and print a message
  if they match.
- Keep the found variable so the "not on the list" message still works.
- Test with a club that is in the list (try different capitalisation)
  and one that is not.
"""

clubs = [
    "Chess Club",
    "Coding Club",
    "Drama Club",
    "Art Club",
    "Music Club",
]

choice = input("Which club are you looking for? ").strip().lower()
found = False

if choice == clubs[0].lower():
    print(f"{clubs[0]} is available.")
    found = True

if choice == clubs[1].lower():
    print(f"{clubs[1]} is available.")
    found = True

if choice == clubs[2].lower():
    print(f"{clubs[2]} is available.")
    found = True

if choice == clubs[3].lower():
    print(f"{clubs[3]} is available.")
    found = True

if choice == clubs[4].lower():
    print(f"{clubs[4]} is available.")
    found = True

if not found:
    print("That club is not on the list.")

"""
OPTIONAL EXTRA:
Move the search into a function called find_club(). Have it return the
matching club name, or None if no club matches.
"""
