from formulas import (
    cal_target,
    carb_g,
    cunning,
    fat_g,
    fatfree,
    maintenance,
    protein_g,
    stjeormen,
    stjeorwomen,
)


def calculate_and_display(data):
    required_fields = ["weight", "height", "age", "sex"]

    if any(data[field] is None for field in required_fields):
        print("You must enter your basic data before calculating!")
        return

    # Calculate BMR
    if data.get("bodyfat") is not None:
        lean_mass = fatfree(data["weight"], data["bodyfat"])
        bmr = cunning(lean_mass)
    elif data["sex"] == "m":
        bmr = stjeormen(data["weight"], data["height"], data["age"])
    else:
        bmr = stjeorwomen(data["weight"], data["height"], data["age"])

    activity_levels = {
        "sedentary": 1.2,
        "light": 1.375,
        "moderate": 1.55,
        "active": 1.725,
        "very active": 1.9,
    }

    print("\nActivity levels: sedentary, light, moderate, active, very active")
    while True:
        act_choice = input("Enter activity level: ").strip().lower()
        if act_choice in activity_levels:
            act_factor = activity_levels[act_choice]
            break
        print("Invalid option. Please choose: sedentary, light, moderate, active, or very active.")

    maint_cal = maintenance(bmr, act_factor)

    goals = {
        "cut": 0.80,       # 20% deficit for weight loss
        "maintain": 1.0,   # Maintenance
        "bulk": 1.15,      # 15% surplus for muscle gain
    }

    print("\nGoals: cut, maintain, bulk")
    while True:
        goal_choice = input("Enter your goal: ").strip().lower()
        if goal_choice in goals:
            goal_factor = goals[goal_choice]
            break
        print("Invalid option. Please choose: cut, maintain, or bulk.")

    target_cal = cal_target(maint_cal, goal_factor)

 # Macros (defaults: 2.0g/kg protein, 25% calories from fat)
    protein = protein_g(data["weight"], 2.0)
    fat = fat_g(target_cal, 0.25)
    carbs = carb_g(target_cal, protein, fat)

    # Display Results
    print("\n================ Results ================")
    print(f"Basal Metabolic Rate (BMR): {bmr:.0f} kcal")
    print(f"Maintenance Calories:       {maint_cal:.0f} kcal")
    print(f"Daily Target Calories:      {target_cal:.0f} kcal")
    print("-----------------------------------------")
    print(f"Protein: {protein:.1f}g ({protein * 4:.0f} kcal)")
    print(f"Fat:     {fat:.1f}g ({fat * 9:.0f} kcal)")
    print(f"Carbs:   {carbs:.1f}g ({carbs * 4:.0f} kcal)")
    print("=========================================\n")

def ask_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

def ask_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid whole number.")

user_data = {
    "weight": None,
    "height": None,
    "age": None,
    "sex": None,
    "bodyfat": None,
}

def input_basic(data):
    data["weight"] = ask_float("Weight (kg): ")
    data["height"] = ask_float("Height (cm): ")
    data["age"] = ask_int("Age (years): ")

    while True:
        sex = input("Sex (m/f): ").strip().lower()
        if sex in ("m", "f"):
            data["sex"] = sex
            break
        print("Please enter 'm' or 'f'.")

def input_advanced(data):
    input_basic(data)
    data["bodyfat"] = ask_float("Body fat percentage (%): ")

def modify_data(data):
    if not any(data.values()):
        print("\nNo data entered yet! Please enter basic or advanced data first.")
        return

    print("\nCurrent Data:")
    for key, value in data.items():
        print(f"  {key}: {value}")

    field = input("\nWhich field would you like to update? ").strip().lower()
    if field in ("weight", "height", "bodyfat"):
        data[field] = ask_float(f"New {field}: ")
    elif field == "age":
        data[field] = ask_int("New age: ")
    elif field == "sex":
        while True:
            s = input("New sex (m/f): ").strip().lower()
            if s in ("m", "f"):
                data["sex"] = s
                break
            print("Please enter 'm' or 'f'.")
    else:
        print(f"Unknown field: '{field}'")

def main():
    user = {"weight": None, "height": None, "age": None, "sex": None, "bodyfat": None}

    while True:
        print("\n--- Nutrition Calculator Menu ---")
        print("1. Enter Basic Data (Weight, Height, Age, Sex)")
        print("2. Enter Advanced Data (+ Body Fat %)")
        print("3. Modify Existing Data")
        print("4. Calculate and Show Results")
        print("5. Exit")

        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            input_basic(user)
        elif choice == "2":
            input_advanced(user)
        elif choice == "3":
            modify_data(user)
        elif choice == "4":
            calculate_and_display(user)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose between 1 and 5.")

if __name__ == "__main__":
    main()
