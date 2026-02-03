from datetime import datetime

FILE_NAME = "bmi_history.csv"

# ---------- MENU ----------
def cho():
    return input(
        "\nA: Imperial system\n"
        "B: Metric system\n"
        "C: Exit\n"
        "D: View BMI History\n"
        "Choose: "
    ).upper()


# ---------- INPUT ----------
def inp():
    name = input("Enter your name: ").strip()
    while True:
        weight = input("Enter your weight: ")
        height = input("Enter your height: ")

        if weight.replace('.', '', 1).isdigit() and height.replace('.', '', 1).isdigit():
            weight = float(weight)
            height = float(height)
            if weight > 0 and height > 0:
                return name, weight, height
            else:
                print("Values must be positive.")
        else:
            print("Enter numeric values only.")


# ---------- BMI ----------
def imp_bmi(w, h):
    return (w / (h ** 2)) * 703

def metric_bmi(w, h):
    return w / (h ** 2)


# ---------- CATEGORY ----------
def checker(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi <= 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


# ---------- WEIGHT CHANGE ----------
def weight_change(bmi, weight, height, system):
    if system == "metric":
        if bmi < 18.5:
            return "GAIN", 18.5 * height * height - weight
        elif bmi > 25:
            return "LOSE", weight - 25 * height * height
    else:
        if bmi < 18.5:
            return "GAIN", (18.5 * height * height) / 703 - weight
        elif bmi > 25:
            return "LOSE", weight - (25 * height * height) / 703
    return "OK", 0


# ---------- SAVE TO CSV ----------
def save_history(name, bmi, category):
    date = datetime.now()

    try:
        f = open(FILE_NAME, "r")
        lines = f.readlines()
        f.close()
    except FileNotFoundError:
        lines = []

    sno = len(lines) + 1
    f = open(FILE_NAME, "a")
    f.write(f"{sno},{name},{date},{bmi:.2f},{category}\n")
    f.close()


# ---------- VIEW HISTORY ----------
def view_history():
    search_name = input("Enter name to view history: ").strip().lower()

    try:
        f = open(FILE_NAME, "r")
        lines = f.readlines()
        f.close()
    except FileNotFoundError:
        print("\nNo BMI history found.")
        return

    found = False
    print("\n--- BMI HISTORY ---")
    print("S.No | Name | Date & Time | BMI | Category")
    print("-" * 55)

    for line in lines:
        sno, name, date, bmi, category = line.strip().split(",")
        if name.lower() == search_name:
            print(f"{sno} | {name} | {date} | {bmi} | {category}")
            found = True

    if not found:
        print("No records found for this name.")


# ---------- MAIN ----------
while True:
    choice = cho()

    if choice == 'C':
        print("Program exited.")
        break

    if choice == 'D':
        view_history()
        continue

    if choice not in ('A', 'B'):
        print("Invalid choice.")
        continue

    system = "imperial" if choice == 'A' else "metric"
    unit = "lbs" if choice == 'A' else "kg"

    name, weight, height = inp()

    bmi = imp_bmi(weight, height) if system == "imperial" else metric_bmi(weight, height)
    category = checker(bmi)

    print("\n--- BMI REPORT ---")
    print(f"Name       : {name}")
    print(f"BMI Value  : {bmi:.2f}")
    print(f"Category   : {category}")

    action, value = weight_change(bmi, weight, height, system)
    if action != "OK":
        print(f"You need to {action} {value:.2f} {unit} to reach Normal BMI")

    save_history(name, bmi, category)