# Assignment 2 - Modules, Scenario 2: Project Team Allocation
# Run: python 02_02_Project_Team_Allocation.py 3
import sys
import math
import random
import datetime
from itertools import combinations
from collections import defaultdict
from functools import reduce

students = [
    ("Anita", "CSE", 85), ("Rahul", "CSE", 78),
    ("Priya", "CSE", 92), ("Kiran", "CSE", 80),
    ("Sneha", "Data Science", 88), ("Vikram", "Data Science", 76),
    ("Meera", "Data Science", 91), ("Arjun", "AI", 84),
    ("Divya", "AI", 89), ("Rohan", "AI", 77),
    ("Neha", "Cyber Security", 82), ("Siddharth", "Cyber Security", 86)
]

# Read team size from command line. Default is 3.
team_size = int(sys.argv[1]) if len(sys.argv) > 1 else 3

# Group students by department automatically.
groups = defaultdict(list)
for name, department, marks in students:
    groups[department].append((name, marks))

# Use CSE for the demonstration, as in the assignment answer.
department = "CSE"
if team_size <= 0 or team_size > len(groups[department]):
    print("Invalid team size for", department)
else:
    # Generate all possible teams and randomly select one.
    teams = list(combinations(groups[department], team_size))
    team = random.sample(teams, 1)[0]

    # Calculate total and average marks using the required modules.
    total = reduce(lambda x, student: x + student[1], team, 0)
    average = math.fsum(student[1] for student in team) / team_size

    print("Team Size:", team_size)
    print("Allocation Date:", datetime.date.today().strftime("%d-%m-%Y"))
    print("Department:", department)
    print("Selected Team:")
    for name, marks in team:
        print(name, "-", marks)
    print("Total Marks:", total)
    print(f"Average Marks: {average:.2f}")
