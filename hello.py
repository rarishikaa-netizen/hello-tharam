from datetime import date

name = "Rishikaa"
about_me = "I am learning to code and starting my first internship."
learning_goals = [
    "Python fundamentals (variables, loops, functions)",
    "How to use Github to upload my projects",
    "How to read and debug my own code",
    "How to build a small Python project"
]

today = date.today()
target_day = date(2026, 12, 5)
days_left = (target_day - today).days

print("===================================")
print("      MY INTRODUCTION CARD")
print("===================================")
print(f"Name: {name}")
print(f"About me: {about_me}")
print()
print("Three things I want to learn in this internship:")
for number, goal in enumerate(learning_goals, start=1):
    print(f"  {number}. {goal}")
print()
print(f"Today's date: {today}")
print(f"Days until 5 December 2026: {days_left}")
print("===================================")
