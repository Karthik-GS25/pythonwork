"""58. Allocate a random course project team from department groups."""

from collections import defaultdict
from itertools import combinations
from functools import reduce
from datetime import datetime
import random
import math
import sys

# Student details: Name, Department, Marks
students = [
    ("Anita", "CSE", 85),
    ("Rahul", "CSE", 78),
    ("Priya", "CSE", 92),
    ("Kiran", "CSE", 88),
    ("Dev", "Data Science", 80),
    ("Arun", "Data Science", 85),
    ("Sneha", "Data Science", 91),
    ("Ravi", "AI", 82),
    ("Meera", "AI", 89),
    ("Ajay", "AI", 76),
    ("Sara", "Cyber Security", 90),
    ("Rohan", "Cyber Security", 84)
]


size = int(sys.argv[1])


groups = defaultdict(list)

for student in students:
    groups[student[1]].append(student)


teams = []

for dept, members in groups.items():
    if len(members) >= size:
        for team in combinations(members, size):
            teams.append((dept, team))

if size <= 0 or not teams:
    print("Invalid team size")

else:

    dept, team = random.sample(teams, 1)[0]


    total = reduce(lambda a, b: a + b[2], team, 0)
    average = total / size

 
    today = datetime.now().strftime("%d-%m-%Y")

 
    print("===== PROJECT TEAM ALLOCATION =====")
    print("Team Size:", size)
    print("Allocation Date:", today)
    print("Department:", dept)
    print("Selected Team:")

    for i, student in enumerate(team, 1):
        print(f"{i}. {student[0]} - {student[2]}")

    print("Total Marks:", total)
    print(f"Average Marks: {average:.2f}")
