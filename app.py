from flask import Flask, render_template, request
from formulas import (
    stjeormen,
    stjeorwomen,
    fatfree,
    cunning,
    maintenance,
    cal_target,
    protein_g,
    fat_g,
    carb_g,
)

app = Flask(__name__)

ACTIVITY_FACTORS = {
    "sedentary": 1.2,
    "light": 1.375,
    "moderate": 1.55,
    "active": 1.725,
    "very_active": 1.9,
}

GOAL_FACTORS = {
    "cut": 0.80,
    "maintain": 1.0,
    "bulk": 1.15,
}

@app.route("/", methods=["GET", "POST"])
def index():
    results = None
    error = None

    if request.method == "POST":
        try:
            weight = float(request.form["weight"])
            height = float(request.form["height"])
            age = int(request.form["age"])
            sex = request.form["sex"]
            act_choice = request.form["activity"]
            goal_choice = request.form["goal"]

            # Optional body fat
            bodyfat_raw = request.form.get("bodyfat", "").strip()
            bodyfat = float(bodyfat_raw) if bodyfat_raw else None

            # BMR
            if bodyfat is not None:
                lean_mass = fatfree(weight, bodyfat)
                bmr = cunning(lean_mass)
            elif sex == "male":
                bmr = stjeormen(weight, height, age)
            else:
                bmr = stjeorwomen(weight, height, age)

            act_factor = ACTIVITY_FACTORS[act_choice]
            goal_factor = GOAL_FACTORS[goal_choice]

            maint = maintenance(bmr, act_factor)
            target = cal_target(maint, goal_factor)

            prot = protein_g(weight, 2.0)
            fat = fat_g(target, 0.25)
            carbs = carb_g(target, prot, fat)

            results = {
                "bmr": round(bmr),
                "maintenance": round(maint),
                "target": round(target),
                "protein": round(prot, 1),
                "fat": round(fat, 1),
                "carbs": round(carbs, 1),
            }

        except ValueError:
            error = "Please enter valid numeric values for weight, height, and age."

    return render_template("index.html", results=results, error=error)

if __name__ == "__main__":
    app.run(debug=True)
