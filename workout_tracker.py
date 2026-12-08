import datetime

#predefined workout library categorizing common exercises
WORKOUT_LIBRARY = {
    "Chest": [
        "Barbell Bench Press", "Dumbbell Bench Press", "Incline Dumbbell Press", "Decline Barbell Press",
        "Smith Machine Bench Press", "Smith Machine Incline Press", "Chest Flyes", "Push-ups", "Cable Crossovers", "Dips"
    ],
    "Back": [
        "Deadlift", "Pull-ups", "Lat Pulldowns", "Bent-Over Barbell Rows",
        "One-Arm Dumbbell Rows", "Seated Cable Rows", "T-Bar Rows"
    ],
    "Arms": [
        "Barbell Bicep Curls", "Dumbbell Hammer Curls", "Preacher Curls", "Dumbbell Curls",
        "Tricep Overhead Extensions", "Tricep Rope Pushdowns", "Skull Crushers", "Concentration Curls"
    ],
    "Shoulders": [
        "Overhead Barbell Press", "Dumbbell Lateral Raises", "Front Raises",
        "Rear Delt Flyes", "Arnold Press", "Shrugs", "Dumbbell Shoulder Press"
    ],
    "Legs": [
        "Back Squats", "Leg Press", "Romanian Deadlifts", "Bulgarian Split Squats", "Front Squats",
        "Lunges", "Leg Extensions", "Hamstring Curls", "Calf Raises", "Dumbbell Squats"
    ],
    "Cardio": [
        "Running", "Cycling", "Swimming", "Rowing",
        "Elliptical", "Jump Rope", "Stair Climber", "Treadmill Walk"
    ]
}

# Pre-configured Preset Workouts
PRESET_ROUTINES = {
    "Push Day (Chest/Shoulders/Triceps)": [
        ("Barbell Bench Press", "Chest"),
        ("Incline Dumbbell Press", "Chest"),
        ("Overhead Barbell Press", "Shoulders"),
        ("Dips", "Chest"),
        ("Tricep Rope Pushdowns", "Arms")
    ],
    "Pull Day (Back/Biceps)": [
        ("Pull-ups", "Back"),
        ("Lat Pulldown", "Back"),
        ("Barbell Bicep Curls", "Arms"),
        ("One-Arm Dumbbell Rows", "Back"),
        ("Cable Curls", "Arms")
    ],
    "Leg Day": [
        ("Barbell Squats", "Legs"),
        ("Romanian Deadlifts", "Legs"),
        ("Leg Press", "Legs"),
        ("Calf Raises", "Legs")
    ]
}

class User:
    #this is the user class and contains all of the information for a SINGLE user
    def __init__(self, username, password, name, age, weight, gender, workout_history=None, is_admin=False):
        self.username = username
        self.password = password
        self.name = name
        self.age = age
        self.weight = weight
        self.gender = gender
        self.is_admin = is_admin
        if workout_history is not None:
            self.workout_history = workout_history
        else:
            self.workout_history = []

        #dictionary to save user's custom workouts that they want
        self.custom_templates = {}
        #list to store saved hypothetical 1RM calculations for the user
        self.one_rep_max_calculator_history = []

        #list to track weight changes over time
        self.weight_history = []
        self._log_weight(weight)

    #function that logs a users weight at a given time (whenever they change it)
    #goal is for user to be able to track weight over a long period of time
    #we are adding a dictionary do our list
    def _log_weight(self, weight_val):
        timestamp = datetime.datetime.now().strftime("%b %d %Y, %H:%M")
        self.weight_history.append({
            "weight": weight_val,
            "timestamp": timestamp
        })

    #from here all the way down to get_workout_history are all just update/get methods
    def update_age(self, new_age):
        self.age = new_age

    def update_name(self, new_name):
        self.name = new_name

    def update_weight(self, new_weight):
        self.weight = new_weight
        self._log_weight(new_weight)  #automatically record the updated weight

    def update_gender(self, new_gender):
        self.gender = new_gender

    def add_workout(self, workout):
        self.workout_history.append(workout)

    def get_workout_history(self):
        return self.workout_history

    def count_workout_occurrences(self, name):
        count = 0
        for w in self.workout_history:
            if w.base_name.lower() == name.lower():
                count += 1
        return count

#this is the class for a single exercise
#every exercise just has a name and then a category
class Exercise:
    def __init__(self, name, category):
        self.name = name
        self.category = category

#a lifting exercise is a type of Exercise, and each lift has a certain number of "sets"
#as oppose to a cardio exercise which we will calculate with duration and distance
class LiftingExercise(Exercise):
    def __init__(self, name, category):
        super().__init__(name, category)
        self.sets = []

    def add_set(self, reps, weight):
        self.sets.append((reps, weight))

#cardioexercise is a type of Exercise but it has duration and distance instead of sets
class CardioExercise(Exercise):
    def __init__(self, name, category, duration, distance):
        super().__init__(name, category)
        self.duration = duration
        self.distance = distance

#a workout is an aggregation of exercises, done in one "lift" or "run" or something else
#this is what we are really trying to keep track of
#each workout has a date, name, and exercises perfoemed. We can append exercises to our workouts!
class Workout:
    def __init__(self, name):
        self.base_name = name
        self.display_name = name
        self.date = datetime.date.today().strftime('%b %d, %Y')
        self.exercises = []

    def add_exercise(self, exercise):
        self.exercises.append(exercise)

#this is part of our bootstrap - as an admin i will keep track of all the users and register them
#here is where we register and authenticate our users
class WorkoutLog:
    def __init__(self):
        self.users = HashTable()  #references the standalone class from earlier cells

    def register_user(self, user):
        return self.users.insert(user.username, user)

    def authenticate_user(self, username, password):
        user = self.users.search(username)
        if user is not None:
            if user.password == password:
                return user
        return None


#input helper functions with retries
def read_float(prompt):
    while True:
        user_input = input(prompt).strip()
        try:
            val = float(user_input)
            if val >= 0:
                return val
            else:
                print("Value cannot be negative. Please try again.")
        except ValueError:
            print(f"Invalid numerical input '{user_input}'. Please enter a valid decimal number.")

#ensuring that a user is properly entering an int
def read_int(prompt):
    while True:
        user_input = input(prompt).strip()
        try:
            val = int(user_input)
            if val >= 0:
                return val
            else:
                print("Value cannot be negative. Please try again.")
        except ValueError:
            print(f"Invalid integer input '{user_input}'. Please enter a valid integer.")

#for log in - we are trying to handle the user entering into the system
#if they enter the username and password right than they are logged in and user is returned
def handle_login(log_system):
    username = input("Username: ").strip()
    password = input("Password: ").strip()
    user = log_system.authenticate_user(username, password)
    if user is not None:
        print(f"\nLogin successful! Welcome back, {user.name}.")
        return user
    else:
        print("\nInvalid username or password. Please try again.")
        return None

#handling registration is pretty complicated
#however all we do is make sure that their username is unique and then we take all
#of their information
def handle_registration(log_system):
    username = input("Choose a unique Username: ").strip()
    if log_system.users.search(username) is not None:
        print("\nThis username is already taken. Please try another one.")
        return
    password = input("Choose a Password: ").strip()
    name = input("Enter your name: ").strip()
    age = read_int("Enter your age: ")
    weight = read_float("Enter your weight (lbs/kgs): ")
    gender = input("Enter your gender: ").strip()

    #with all this info we create the new user and if it properly inserts then returns true
    new_user = User(username, password, name, age, weight, gender)
    if log_system.register_user(new_user):
        print(f"\nRegistration successful! You can now log in as '{username}'.")
    else:
        print("\nRegistration failed.")

#this is the function for logging a new workout
#again, pretty complicated because we have to make sure it's easy for the user to use
#my vision is that entering a number here is akin to clicking a button on a phone or something like that
def log_new_workout(current_user):
    print("\nWhat type of workout would you like to log?")
    print("1. Use one of our default workout templates")
    print("2. Use one of your custom workout templates")
    print("3. Create a brand new custom template and name it")
    print("4. Go back to the main dashboard")
    log_choice = input("Select an option (1-4): ").strip()

    #if the user enters 4 or back we take them back to the main dashboard
    if log_choice == "4":
        print("\nReturning to Dashboard...")
        return
    elif log_choice.lower() == "back":
        print("\nReturning to Dashboard...")
        return

    #if they choose our default templates, we take them through that
    #we are printing the options out with the enumerate function
    if log_choice == "1":
        presets = list(PRESET_ROUTINES.keys())
        print("\nSelect a Default Preset Routine (or enter '0' to go back):")
        for idx, p_name in enumerate(presets, 1):
            print(f"{idx}. {p_name}")
        #get the user input and if they want to go back we return to dashboard
        raw_sel = input("Select index: ").strip()
        if raw_sel == "0":
            print("\nReturning to Dashboard...")
            return
        elif raw_sel.lower() == "back":
            print("\nReturning to Dashboard...")
            return
        #from here we are going to try to log the user's selected workout now
        try:
            #convert users selection to int, subtract one due to the 0 option
            p_idx = int(raw_sel) - 1
            selected_preset = presets[p_idx]

            new_workout = Workout(selected_preset)
            new_workout.display_name = f"{selected_preset}: {new_workout.date}"

            #allow the user to enter their stats for cardio or lifting
            for ex_name, ex_category in PRESET_ROUTINES[selected_preset]:
                if ex_category == "Cardio":
                    print(f"\nSetting up stats for Cardio: {ex_name}")
                    duration = read_float("Enter duration (minutes): ")
                    distance = read_float("Enter distance: ")
                    new_workout.add_exercise(CardioExercise(ex_name, ex_category, duration, distance))
                else:
                    print(f"\nSetting up stats for Lifting: {ex_name}")
                    lifting = LiftingExercise(ex_name, ex_category)
                    num_sets = read_int("How many sets? ")
                    for s in range(1, num_sets + 1):
                        reps = read_int(f"  Set {s} reps: ")
                        weight = read_float(f"  Set {s} weight: ")
                        lifting.add_set(reps, weight)
                    new_workout.add_exercise(lifting)

            current_user.add_workout(new_workout)
            print(f"\nSaved preset workout session successfully as '{new_workout.display_name}'!")
        except IndexError:
            print("\nInvalid index selection. Session logging aborted.")

    #if they would like to select from their own custom template
    elif log_choice == "2":
        if not current_user.custom_templates:
            print("\nYou do not have any saved custom templates yet. Try option 3 to create one!")
            return

        #we convert the templates from a user into a list and then use
        #the enumerate function to list them all out to the user
        templates = list(current_user.custom_templates.keys())
        print("\nSelect a Saved Custom Template (or enter '0' to go back):")
        for idx, t_name in enumerate(templates, 1):
            print(f"{idx}. {t_name}")
        raw_sel = input("Select index: ").strip()
        #return to dashboard if the user asks to
        if raw_sel == "0":
            print("\nReturning to Dashboard...")
            return
        elif raw_sel.lower() == "back":
            print("\nReturning to Dashboard...")
            return
        #from here we are going to try to access their custom template
        #we are then going to add a new workout for the specified date
        #after that, we are going to go through all of the categories and have
        #the user enter workout information based off of this
        try:
            t_idx = int(raw_sel) - 1
            selected_template_name = templates[t_idx]

            new_workout = Workout(selected_template_name)
            new_workout.display_name = f"{selected_template_name}: {new_workout.date}"

            for ex_name, ex_category in current_user.custom_templates[selected_template_name]:
                if ex_category == "Cardio":
                    print(f"\nSetting up stats for Cardio: {ex_name}")
                    duration = read_float("Enter duration (minutes): ")
                    distance = read_float("Enter distance: ")
                    new_workout.add_exercise(CardioExercise(ex_name, ex_category, duration, distance))
                else:
                    print(f"\nSetting up stats for Lifting: {ex_name}")
                    lifting = LiftingExercise(ex_name, ex_category)
                    num_sets = read_int("How many sets? ")
                    for s in range(1, num_sets + 1):
                        reps = read_int(f"  Set {s} reps: ")
                        weight = read_float(f"  Set {s} weight: ")
                        lifting.add_set(reps, weight)
                    new_workout.add_exercise(lifting)

            current_user.add_workout(new_workout)
            print(f"\nSaved custom routine workout session successfully as '{new_workout.display_name}'!")
        except IndexError:
            print("\nInvalid index. Template loading aborted.")

    #from here a user can enter a custom workout
    #this is their way to create a "new" workout if they don't like the
    #predefined workout templates or do something different for a while
    elif log_choice == "3":
        session_name = input("Enter a name for this new custom workout layout (or enter 'back' to go back): ").strip()
        if session_name.lower() == "back":
            print("\nReturning to Dashboard...")
            return
        if not session_name:
            print("Name cannot be empty.")
            return

        new_workout = Workout(session_name)
        new_workout.display_name = f"{session_name}: {new_workout.date}"

        template_structure = []
        print(f"\nStarted configuring custom session: '{new_workout.display_name}'!")

        #add an exercise builder loop
        while True:
            print("\n--- Exercise Builder ---")
            print("1. Add an Exercise from Category Bank")
            print("2. Add a Custom Exercise Name (e.g. Bulgarian Split Squats)")
            print("3. Finish and Save Custom Workout")
            build_choice = input("Select an option (1-3): ").strip()

            if build_choice == "3":
                break

            if build_choice == "1":
                categories = list(WORKOUT_LIBRARY.keys())
                print("\nSelect a Category:")
                for idx, cat in enumerate(categories, 1):
                    print(f"{idx}. {cat}")
                try:
                    cat_sel = int(input("Select index: ")) - 1
                    selected_category = categories[cat_sel]
                except (ValueError, IndexError):
                    print("Invalid selection.")
                    continue

                exercises = WORKOUT_LIBRARY[selected_category]
                print(f"\nSelect an exercise from {selected_category}:")
                for idx, ex in enumerate(exercises, 1):
                    print(f"{idx}. {ex}")
                try:
                    ex_sel = int(input("Select index: ")) - 1
                    selected_ex_name = exercises[ex_sel]
                except (ValueError, IndexError):
                    print("Invalid selection.")
                    continue

                if selected_category == "Cardio":
                    duration = read_float("Enter duration (minutes): ")
                    distance = read_float("Enter distance: ")
                    new_workout.add_exercise(CardioExercise(selected_ex_name, selected_category, duration, distance))
                else:
                    lifting = LiftingExercise(selected_ex_name, selected_category)
                    num_sets = read_int("How many sets? ")
                    for s in range(1, num_sets + 1):
                        reps = read_int(f"  Set {s} reps: ")
                        weight = read_float(f"  Set {s} weight: ")
                        lifting.add_set(reps, weight)
                    new_workout.add_exercise(lifting)
                template_structure.append((selected_ex_name, selected_category))
                print(f"Logged {selected_ex_name} into workout layout!")

            #this allows the user to go through and adda nother exercise
            elif build_choice == "2":
                custom_name = input("Enter Custom Exercise Name: ").strip()
                if not custom_name:
                    print("Exercise name cannot be empty.")
                    continue
                print("Select Exercise Type Category:")
                print("1. Lifting")
                print("2. Cardio")
                type_choice = input("Select Option (1-2): ").strip()

                if type_choice == "2":
                    category = "Cardio"
                    duration = read_float("Enter duration (minutes): ")
                    distance = read_float("Enter distance: ")
                    new_workout.add_exercise(CardioExercise(custom_name, category, duration, distance))
                else:
                    category = "Custom Lifting"
                    lifting = LiftingExercise(custom_name, category)
                    num_sets = read_int("How many sets? ")
                    for s in range(1, num_sets + 1):
                        reps = read_int(f"  Set {s} reps: ")
                        weight = read_float(f"  Set {s} weight: ")
                        lifting.add_set(reps, weight)
                    new_workout.add_exercise(lifting)
                template_structure.append((custom_name, category))
                print(f"Logged Custom Exercise '{custom_name}' into workout layout!")

        current_user.add_workout(new_workout)
        save_temp = input("\nWould you like to save this custom sequence configuration as a template layout for next time? (y/n): ").strip().lower()
        if save_temp == 'y':
            current_user.custom_templates[session_name] = template_structure
            print(f"Template layout saved under the name: {session_name}")

#this allows us to directly append exercises to our last-logged active session
#super handy if you forgot to enter an exercise earlier or want to log on the fly!
def log_exercise_to_active(current_user):
    history = current_user.get_workout_history()
    if not history:
        print("\nPlease start or configure a workout session first.")
        return
    active_workout = history[-1]
    print(f"\nLogging exercise for active session: '{active_workout.display_name}'")

    categories = list(WORKOUT_LIBRARY.keys())
    print("\nSelect a Category:")
    for i, category in enumerate(categories, 1):
        print(f"{i}. {category}")
    try:
        cat_idx = int(input("Select index: ")) - 1
        selected_category = categories[cat_idx]
    except (ValueError, IndexError):
        print("Invalid selection.")
        return

    exercises = WORKOUT_LIBRARY[selected_category]
    print(f"\nSelect an exercise from {selected_category}:")
    for i, ex in enumerate(exercises, 1):
        print(f"{i}. {ex}")
    try:
        ex_idx = int(input("Select index: ")) - 1
        selected_exercise_name = exercises[ex_idx]
    except (ValueError, IndexError):
        print("Invalid selection.")
        return

    if selected_category == "Cardio":
        duration = read_float("Enter duration (minutes): ")
        distance = read_float("Enter distance: ")
        cardio = CardioExercise(selected_exercise_name, selected_category, duration, distance)
        active_workout.add_exercise(cardio)

        if getattr(active_workout, '_associated_template', None) is not None:
            active_workout._associated_template.append((selected_exercise_name, selected_category))

        print(f"\nLogged {selected_exercise_name} successfully!")
    else:
        lifting = LiftingExercise(selected_exercise_name, selected_category)
        num_sets = read_int("How many sets? ")
        for s in range(1, num_sets + 1):
            reps = read_int(f"  Set {s} reps: ")
            weight = read_float(f"  Set {s} weight: ")
            lifting.add_set(reps, weight)
        active_workout.add_exercise(lifting)

        if getattr(active_workout, '_associated_template', None) is not None:
            active_workout._associated_template.append((selected_exercise_name, selected_category))

        print(f"\nLogged {selected_exercise_name} with {num_sets} sets successfully!")

#this function pulls up all past logged workouts sequentially
#if the user chooses to, they can enter a specific number to dissect all sets, weights, and reps of that session
def view_history(current_user):
    #pull history first, warn them if they haven't worked out yet
    history = current_user.get_workout_history()
    if not history:
        print("\nNo workout history found yet. Log some workouts first!")
        return

    #list everything out nicely with a sequential count
    print("\n=== Numbered Workout Log ===")
    for idx, session in enumerate(history, 1):
        print(f"{idx}. {session.display_name}")

    #allow them to inspect a specific session on the fly by selecting its index
    inspect_choice = input("\nEnter the number of a workout to inspect stats (or press Enter to return): ").strip()
    if inspect_choice:
        try:
            inspect_idx = int(inspect_choice) - 1
            if 0 <= inspect_idx < len(history):
                selected_session = history[inspect_idx]
                print(f"\n=== {selected_session.display_name} Details ===")
                print(f"Date: {selected_session.date}")
                if not selected_session.exercises:
                    print("  (No exercises recorded in this session)")
                for ex in selected_session.exercises:
                    if isinstance(ex, LiftingExercise):
                        set_details = ", ".join([f"{s[0]} reps @ {s[1]} lbs" for s in ex.sets])
                        print(f"  - [{ex.category}] {ex.name}: {set_details}")
                    elif isinstance(ex, CardioExercise):
                        print(f"  - [{ex.category}] {ex.name}: {ex.duration} min, {ex.distance} units")
            else:
                print("Number out of range.")
        except ValueError:
            print("Invalid selection.")

#here is where we look through all of our history using keyword matching
#it searches exercise names, categories, or session names to show matching details!
def search_history(current_user):
    #let's query the database using simple text matching on workout descriptors
    history = current_user.get_workout_history()
    if not history:
        print("\nNo history recorded to search yet.")
        return

    query = input("\nEnter exercise name, category, or session keyword to search: ").lower().strip()
    print(f"\n=== Search Results for '{query}' ===")
    found = False
    for session in history:
        session_matches = query in session.base_name.lower() or query in session.date
        matching_exercises = []
        for ex in session.exercises:
            if query in ex.name.lower() or query in ex.category.lower():
                matching_exercises.append(ex)

        if session_matches or matching_exercises:
            found = True
            print(f"\nMatched Session: {session.display_name}")

            # Print entire session output with full stats
            if not session.exercises:
                print("  (No exercises recorded in this session)")
            for ex in session.exercises:
                if isinstance(ex, LiftingExercise):
                    set_details = ", ".join([f"{s[0]} reps @ {s[1]} lbs" for s in ex.sets])
                    print(f"  - [{ex.category}] {ex.name}: {set_details}")
                elif isinstance(ex, CardioExercise):
                    print(f"  - [{ex.category}] {ex.name}: {ex.duration} min, {ex.distance} units")
    if not found:
        print("No matching sessions or exercises found.")

#this runs our 1-Rep Max calculator and manages calculator history
#it uses the Epley formula to estimate strength and saves results to track user milestones!
def handle_one_rep_max_calculator(current_user):
    #welcome the user to their formula calculator
    print("\n--- 1RM Calculator & Historical Tracker ---")
    print("1. Calculate Estimated One-Rep Max")
    print("2. View Estimated One-Rep Max History")
    print("3. Return to Dashboard")
    choice = input("Select Option: ").strip()

    #run the Epley estimation if they chose option 1
    if choice == "1":
        exercise_name = input("Enter Exercise Name (e.g. Bench Press): ").strip()
        if not exercise_name:
            print("Exercise name cannot be empty.")
            return
        weight = read_float("Enter weight lifted: ")
        reps = read_int("Enter number of reps completed: ")
        if weight <= 0:
            print("Weight and reps must be greater than zero.")
            return
        elif reps <= 0:
            print("Weight and reps must be greater than zero.")
            return

        # Epley formula: 1RM = weight * (1 + reps/30)
        if reps == 1:
            estimated_1rm = weight
        else:
            estimated_1rm = weight * (1 + reps / 30.0)

        estimated_1rm = round(estimated_1rm, 1)
        timestamp = datetime.datetime.now().strftime("%b %d %Y, %H:%M")

        record = {
            "exercise": exercise_name,
            "weight": weight,
            "reps": reps,
            "estimated_1rm": estimated_1rm,
            "timestamp": timestamp
        }
        current_user.one_rep_max_calculator_history.append(record)

        print(f"\nEstimated One-Rep Max for '{exercise_name}': {estimated_1rm} lbs")
        print("This calculation has been saved to your personal calculator history!")

    #let them check out how they've progressed in past calculators
    elif choice == "2":
        print("\n=== Saved One-Rep Max Calculations ===")
        if not current_user.one_rep_max_calculator_history:
            print("No calculator history recorded yet.")
            return
        for entry in current_user.one_rep_max_calculator_history:
            print(f"[{entry['timestamp']}] {entry['exercise']}: Estimated 1RM = {entry['estimated_1rm']} lbs (from {entry['weight']} lbs x {entry['reps']} reps)")

#this handles custom profile configuration tweaks
#it updates standard items like age or weight and checks for conflicts if the username changes!
def handle_profile_settings(current_user, log_system):
    #simple dashboard to alter core personal parameters
    print("\n--- Profile Settings ---")
    print("1. Change Name")
    print("2. Change Age")
    print("3. Change Weight")
    print("4. Change Gender")
    print("5. Change Username (Conflict Checked)")
    print("6. Return to Dashboard")

    choice = input("Select Option: ").strip()
    if choice == "1":
        new_name = input("Enter new name: ").strip()
        if new_name:
            current_user.update_name(new_name)
            print("Name updated successfully!")
    elif choice == "2":
        new_age = read_int("Enter new age: ")
        current_user.update_age(new_age)
        print("Age updated successfully!")
    elif choice == "3":
        new_weight = read_float("Enter new weight: ")
        current_user.update_weight(new_weight)
        print("Weight updated successfully!")
    elif choice == "4":
        new_gender = input("Enter new gender: ").strip()
        if new_gender:
            current_user.update_gender(new_gender)
            print("Gender updated successfully!")
    elif choice == "5":
        #username update requires validating against the global directory table
        new_username = input("Enter unique new username: ").strip()
        if not new_username:
            print("Username cannot be empty.")
            return
        if new_username == current_user.username:
            print("You are already using this username.")
            return
        if log_system.users.search(new_username) is not None:
            print("\n[Error] Conflict detected! This username is already taken.")
            return

        # Safely migrate in our HashTable
        log_system.users.remove(current_user.username)
        current_user.username = new_username
        log_system.users.insert(new_username, current_user)
        print("Username updated successfully!")

#this is our admin panel that only administrative accounts can view
#it lets administrative staff view a registry directory, inspect users, and manage account details!
def handle_admin_hub(current_user, log_system):
    #security checkpoint before displaying admin features
    if not current_user.is_admin:
        print("\n[Error] Unauthorized. Admin permissions required.")
        return

    #admin main loop for controlling account settings
    while True:
        print("\n=== Administrative Management Hub ===")
        print("1. View Registered User Directory")
        print("2. Inspect User Lifts & Workouts")
        print("3. Create New User Account")
        print("4. Delete User Account")
        print("5. Modify User's Username")
        print("6. Return to Dashboard")

        choice = input("Select admin action: ").strip()
        if choice == "1":
            #retrieve everything from HashTable bucket lists
            users = log_system.users.get_all_values()
            print("\n--- Registered User Directory ---")
            for u in users:
                if u.is_admin:
                    status = "Admin"
                else:
                    status = "User"
                print(f"- {u.username} | Name: {u.name} | Role: {status} | Age: {u.age} | Weight: {u.weight}")

        elif choice == "2":
            #peek into other users history database without logged in switch
            tgt = input("Enter username to inspect: ").strip()
            u_obj = log_system.users.search(tgt)
            if u_obj is None:
                print("User not found.")
            else:
                print(f"\n--- Detailed Stats for {u_obj.name} ({u_obj.username}) ---")
                history = u_obj.get_workout_history()
                if not history:
                    print("No workouts recorded yet.")
                for s in history:
                    print(f"Workout: {s.display_name}")
                    for ex in s.exercises:
                        if isinstance(ex, LiftingExercise):
                            lift_recs = ", ".join([f"{sets[0]} reps @ {sets[1]} lbs" for sets in ex.sets])
                            print(f"  - [{ex.category}] {ex.name}: {lift_recs}")
                        elif isinstance(ex, CardioExercise):
                            print(f"  - [{ex.category}] {ex.name}: {ex.duration} min, {ex.distance} dist")

        elif choice == "3":
            #onboard custom register flows
            handle_registration(log_system)

        elif choice == "4":
            #ban and remove accounts from our master directory lookup
            tgt = input("Enter username to delete: ").strip()
            if tgt == current_user.username:
                print("You cannot delete your own administrative account.")
                continue
            u_obj = log_system.users.search(tgt)
            if u_obj is None:
                print("User not found.")
            else:
                log_system.users.remove(tgt)
                print(f"Successfully deleted user account: '{tgt}'")

        elif choice == "5":
            #force rename on username conflicts or cleanup tasks
            tgt = input("Enter username to rename: ").strip()
            u_obj = log_system.users.search(tgt)
            if u_obj is None:
                print("User not found.")
                continue
            new_u = input("Enter new unique username: ").strip()
            if not new_u:
                print("Username cannot be empty.")
                continue
            if log_system.users.search(new_u) is not None:
                print("That username is already taken.")
                continue

            log_system.users.remove(tgt)
            u_obj.username = new_u
            log_system.users.insert(new_u, u_obj)
            print(f"Successfully renamed user '{tgt}' to '{new_u}'!")

        elif choice == "6":
            break
