from datetime import datetime
import time

subjects = []
exam_date = None
performance = {}
streak = 0

def stu_engine():
    today = datetime.today()
    days_left = (exam_date - today).days if exam_date else 30
    total_score = 0

    for sub in subjects:
        urgency = 2.0 if days_left <= 7 else 1.5 if days_left <= 14 else 1.0
        weakness = 1.6 if performance[sub["name"]] < 60 else 1.0
        fatigue = 0.8 if streak >= 5 else 1.0
        focus = 1.3 if sub["focus"] else 1.0

        sub["stu_score"] = (
            sub["difficulty"]
            * sub["priority"]
            * urgency
            * weakness
            * fatigue
            * focus
        )
        total_score += sub["stu_score"]

    return total_score, days_left


def add_subjects():
    n = int(input("Number of subjects: "))
    for i in range(n):
        print(f"\nSubject {i+1}")
        name = input("Name: ")
        difficulty = int(input("Difficulty (1-5): "))
        priority = int(input("Priority (1-5): "))
        focus = input("Focus subject? (y/n): ").lower() == 'y'

        subjects.append({
            "name": name,
            "difficulty": difficulty,
            "priority": priority,
            "focus": focus
        })
        performance[name] = 100


def update_priorities():
    print("\n UPDATE PRIORITIES")
    for sub in subjects:
        print(f"\n{sub['name']}")
        sub["priority"] = int(input("New priority (1-5): "))
        sub["focus"] = input("Focus subject? (y/n): ").lower() == 'y'
    print("Priorities updated")


def set_exam_date():
    global exam_date
    exam_date = datetime.strptime(
        input("Enter exam date (YYYY-MM-DD): "), "%Y-%m-%d"
    )
    print("Exam date saved")


def weekly_plan():
    if not subjects:
        print("Add subject first")
        return

    daily_hours = float(input("Daily study hours: "))
    total_score, days_left = stu_engine()

    print("\n WEEKLY PLAN")

    for day in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]:
        print(f"\n {day}")
        for sub in subjects:
            hours = (sub["stu_score"] / total_score) * daily_hours
            print(f"{sub['name']}: {hours:.2f} hrs")

    if days_left <= 7:
        print("\n REMINDER: Exam is very close! Increase revision.")
    elif days_left <= 14:
        print("\n REMINDER: Exam approaching. Stay consistent.")
    else:
        print(f"\n Exam in {days_left} days")


def study_session():
    minutes = int(input("Session duration (minutes): "))
    print("\n REMINDER: Study session started. Stay focused!")

    for m in range(1, minutes + 1):
        time.sleep(60)
        if m % 45 == 0:
            print("BREAK ALERT: Take a 10-minute break")

    print("SESSION COMPLETE")
    print("REMINDER: Revise key points now")

def daily_checklist():
    global streak
    completed = 0

    print("\n DAILY CHECKLIST")
    for sub in subjects:
        done = input(f"Completed {sub['name']}? (y/n): ").lower()
        if done == 'y':
            performance[sub["name"]] = 100
            completed += 1
        else:
            performance[sub["name"]] = 40

    percent = (completed / len(subjects)) * 100
    streak = streak + 1 if percent >= 60 else 0

    print(f"\n Completion: {percent:.2f}%")
    print(f"Study Streak: {streak}")

    if percent < 60:
        print("ALERT: Low productivity today. Improve tomorrow!")
    elif streak >= 5:
        print("REMINDER: Great consistency! Avoid burnout.")

def stu_analysis():
    weak = min(performance, key=performance.get)
    strong = max(performance, key=performance.get)

    print("\n ANALYSIS REPORT")
    print(f"Weak Subject   ➜ {weak} (Needs revision)")
    print(f"Strong Subject ➜ {strong} (Maintain performance)")
    print("Strategy: Practice weak → Revise strong")

def main_menu():
    while True:
        print("\nSTUDY PLANNER")
        print("1 Add Subjects")
        print("2 Update Priorities / Focus")
        print("3 Set Exam Date")
        print("4 View Weekly Plan")
        print("5 Start Study Session")
        print("6 Daily Checklist")
        print("7 Analysis")
        print("8 Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_subjects()
        elif choice == '2':
            update_priorities()
        elif choice == '3':
            set_exam_date()
        elif choice == '4':
            weekly_plan()
        elif choice == '5':
            study_session()
        elif choice == '6':
            daily_checklist()
        elif choice == '7':
            stu_analysis()
        elif choice == '8':
            print("Studt Planner closed. Stay disciplined!")
            break
        else:
            print("Invalid option")

main_menu()
