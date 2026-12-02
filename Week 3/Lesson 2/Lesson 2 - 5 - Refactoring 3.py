"""
TICKET DISCOUNT

Children under 12 and seniors aged 65 or older can receive a 50% ticket
discount, but only if they are members.

The program works, but the discount rules are spread across several if
statements.

TASK:
Refactor the eligibility checks.
Keep the program's behavior the same.

HINTS:
- Write the rule in words first: (age condition) AND (membership condition).
- The two age checks both lead to the same result, so combine them with OR.
- Combine the age result with the membership check using AND.
- Use brackets so the OR is checked before the AND.
- The goal is a single if statement that sets eligible_for_discount.
- Test with ages 8, 30 and 70, each as a member and a non-member.
"""

ticket_price = 20.00

age = int(input("Enter your age: "))
membership = input("Are you a member? (yes/no): ").strip().lower()

eligible_for_discount = False

if age < 12:
    eligible_for_discount = True

if age >= 65:
    eligible_for_discount = True

if membership != "yes":
    eligible_for_discount = False

if eligible_for_discount:
    final_price = ticket_price * 0.50
    print("Member discount applied.")
else:
    final_price = ticket_price
    print("No discount applied.")

print(f"Ticket price: ${final_price:.2f}")
