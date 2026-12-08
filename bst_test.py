import datetime

# Quick Demo of the proposed BST Range Engine
bst = WorkoutBST()

# Create some dummy sessions
session1 = Workout("Push Day")
session2 = Workout("Leg Day")
session3 = Workout("Pull Day")

date1 = datetime.date(2023, 10, 1)
date2 = datetime.date(2023, 10, 15)
date3 = datetime.date(2023, 11, 1)

bst.insert(date1, session1)
bst.insert(date2, session2)
bst.insert(date3, session3)

# Query window k: Oct 10 to Nov 5
filtered_sessions = bst.find_workouts_in_range(datetime.date(2023, 10, 10), datetime.date(2023, 11, 5))
print("=== BST Range Query Output (Filtered workouts in target time-frame) ===")
for s in filtered_sessions:
    print(f"Found Session: {s.base_name}")
