import tkinter as tk
from tkinter import messagebox, ttk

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

# Lookup Tables
ACTIVITY_FACTORS = {
    "Sedentary (little or no exercise)": 1.2,
    "Light (1-3 days/week)": 1.375,
    "Moderate (3-5 days/week)": 1.55,
    "Active (6-7 days/week)": 1.725,
    "Very Active (hard exercise daily)": 1.9,
}

GOAL_FACTORS = {
    "Cut (Weight Loss - 20% deficit)": 0.80,
    "Maintain (Current Weight)": 1.0,
    "Bulk (Muscle Gain - 15% surplus)": 1.15,
}


def on_calculate():
    try:
        weight = float(entry_weight.get())
        height = float(entry_height.get())
        age = int(entry_age.get())
    except ValueError:
        messagebox.showerror("Input Error", "Weight, Height, and Age must be valid numbers.")
        return

    # Check for optional body fat
    bodyfat_str = entry_bodyfat.get().strip()
    bodyfat = None
    if bodyfat_str:
        try:
            bodyfat = float(bodyfat_str)
        except ValueError:
            messagebox.showerror("Input Error", "Body Fat % must be a number.")
            return

    # Calculate BMR
    if bodyfat is not None:
        lean_mass = fatfree(weight, bodyfat)
        bmr = cunning(lean_mass)
    elif combo_sex.get() == "Male":
        bmr = stjeormen(weight, height, age)
    else:
        bmr = stjeorwomen(weight, height, age)

    # Activity & Goals
    act_factor = ACTIVITY_FACTORS[combo_activity.get()]
    goal_factor = GOAL_FACTORS[combo_goal.get()]

    maint_cal = maintenance(bmr, act_factor)
    target_cal = cal_target(maint_cal, goal_factor)

    # Macros (2.0g/kg protein, 25% calories from fat)
    protein = protein_g(weight, 2.0)
    fat = fat_g(target_cal, 0.25)
    carbs = carb_g(target_cal, protein, fat)

    # Update result labels
    lbl_bmr.config(text=f"BMR: {bmr:.0f} kcal")
    lbl_maint.config(text=f"Maintenance: {maint_cal:.0f} kcal")
    lbl_target.config(text=f"Daily Target: {target_cal:.0f} kcal")
    lbl_macros.config(
        text=f"Protein: {protein:.1f}g ({protein * 4:.0f} kcal)\n"
             f"Fat: {fat:.1f}g ({fat * 9:.0f} kcal)\n"
             f"Carbs: {carbs:.1f}g ({carbs * 4:.0f} kcal)"
    )


# --- UI Setup ---
root = tk.Tk()
root.title("Nutrition & Macro Calculator")
root.geometry("420x520")
root.resizable(False, False)

frame = ttk.Frame(root, padding="15")
frame.pack(fill="both", expand=True)

# Inputs
ttk.Label(frame, text="Weight (kg):").grid(row=0, column=0, sticky="w", pady=4)
entry_weight = ttk.Entry(frame, width=20)
entry_weight.grid(row=0, column=1, pady=4)

ttk.Label(frame, text="Height (cm):").grid(row=1, column=0, sticky="w", pady=4)
entry_height = ttk.Entry(frame, width=20)
entry_height.grid(row=1, column=1, pady=4)

ttk.Label(frame, text="Age:").grid(row=2, column=0, sticky="w", pady=4)
entry_age = ttk.Entry(frame, width=20)
entry_age.grid(row=2, column=1, pady=4)

ttk.Label(frame, text="Sex:").grid(row=3, column=0, sticky="w", pady=4)
combo_sex = ttk.Combobox(frame, values=["Male", "Female"], state="readonly", width=18)
combo_sex.current(0)
combo_sex.grid(row=3, column=1, pady=4)

ttk.Label(frame, text="Body Fat % (optional):").grid(row=4, column=0, sticky="w", pady=4)
entry_bodyfat = ttk.Entry(frame, width=20)
entry_bodyfat.grid(row=4, column=1, pady=4)

ttk.Label(frame, text="Activity Level:").grid(row=5, column=0, sticky="w", pady=4)
combo_activity = ttk.Combobox(
    frame, values=list(ACTIVITY_FACTORS.keys()), state="readonly", width=25
)
combo_activity.current(0)
combo_activity.grid(row=5, column=1, pady=4)

ttk.Label(frame, text="Goal:").grid(row=6, column=0, sticky="w", pady=4)
combo_goal = ttk.Combobox(
    frame, values=list(GOAL_FACTORS.keys()), state="readonly", width=25
)
combo_goal.current(1)
combo_goal.grid(row=6, column=1, pady=4)

# Calculate Button
btn_calc = ttk.Button(frame, text="Calculate", command=on_calculate)
btn_calc.grid(row=7, column=0, columnspan=2, pady=15)

# Output Section
ttk.Separator(frame, orient="horizontal").grid(row=8, column=0, columnspan=2, sticky="ew", pady=5)

lbl_bmr = ttk.Label(frame, text="BMR: --", font=("Arial", 10, "bold"))
lbl_bmr.grid(row=9, column=0, columnspan=2, sticky="w", pady=2)

lbl_maint = ttk.Label(frame, text="Maintenance: --", font=("Arial", 10, "bold"))
lbl_maint.grid(row=10, column=0, columnspan=2, sticky="w", pady=2)

lbl_target = ttk.Label(frame, text="Daily Target: --", font=("Arial", 11, "bold"), foreground="blue")
lbl_target.grid(row=11, column=0, columnspan=2, sticky="w", pady=4)

lbl_macros = ttk.Label(frame, text="Macros: --", font=("Arial", 10))
lbl_macros.grid(row=12, column=0, columnspan=2, sticky="w", pady=4)

root.mainloop()
