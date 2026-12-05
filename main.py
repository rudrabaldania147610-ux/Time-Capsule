
import json
from datetime import datetime, date


# Class for creating a capsule
class Capsule:
    def __init__(self, title, message, unlock_date):
        self.title = title
        self.message = message
        self.unlock_date = unlock_date

    # Check capsule status
    def get_status(self):
        today = date.today()

        if today >= self.unlock_date:
            return "Ready"
        else:
            return "Locked"


# File name
FILE_NAME = "capsules.json"

# List to store capsules
capsules = []


# Save capsules into file
def save_capsules():
    data = []

    for capsule in capsules:
        data.append({
            "title": capsule.title,
            "message": capsule.message,
            "unlock_date": capsule.unlock_date.strftime("%d-%m-%Y")
        })

    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)


# Load capsules from file
def load_capsules():
    global capsules

    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)

            for item in data:
                unlock_date = datetime.strptime(
                    item["unlock_date"], "%d-%m-%Y"
                ).date()

                capsule = Capsule(
                    item["title"],
                    item["message"],
                    unlock_date
                )

                capsules.append(capsule)

    except FileNotFoundError:
        capsules = []

    except (json.JSONDecodeError, KeyError, ValueError, TypeError):
        print("Error: Capsule file contains invalid data.")


# Create a new capsule
def create_capsule():
    title = input("Enter title: ").strip()

    if title == "":
        print("Title cannot be empty.")
        return

    for capsule in capsules:
        if capsule.title.lower() == title.lower():
            print("Duplicate title is not allowed.")
            return

    message = input("Enter message: ").strip()

    if message == "":
        print("Message cannot be empty.")
        return

    try:
        unlock_date = datetime.strptime(
            input("Enter unlock date (DD-MM-YYYY): "),
            "%d-%m-%Y"
        ).date()

        if unlock_date < date.today():
            print("Past date is not allowed.")
            return

        capsule = Capsule(title, message, unlock_date)
        capsules.append(capsule)

        save_capsules()

        print("Capsule sealed.")

    except ValueError:
        print("Invalid date! Please use DD-MM-YYYY format.")


# View all capsules
def view_capsules():
    if not capsules:
        print("No capsules found.")
        return

    print("\n===== ALL CAPSULES =====")

    for capsule in capsules:
        print("Title:", capsule.title)
        print("Unlock Date:", capsule.unlock_date.strftime("%d-%m-%Y"))
        print("Status:", capsule.get_status())
        print("------------------------")


# Open a capsule
def open_capsule():
    title = input("Enter title: ").strip()

    for capsule in capsules:
        if capsule.title.lower() == title.lower():

            if capsule.get_status() == "Ready":
                print("\nYour message:")
                print(capsule.message)

            else:
                remaining = (capsule.unlock_date - date.today()).days
                print("This capsule is locked. Come back in",
                      remaining, "days.")

            return

    print("Capsule not found.")


# Find next capsule to unlock
def next_capsule():
    today = date.today()

    locked_capsules = []

    for capsule in capsules:
        if capsule.unlock_date > today:
            locked_capsules.append(capsule)

    if not locked_capsules:
        print("No locked capsules.")
        return

    next_one = min(locked_capsules,
                   key=lambda capsule: capsule.unlock_date)

    print("\n===== NEXT CAPSULE =====")
    print("Title:", next_one.title)
    print("Unlock Date:",
          next_one.unlock_date.strftime("%d-%m-%Y"))

    remaining = (next_one.unlock_date - today).days
    print("Days Remaining:", remaining)


# Main menu
def main():
    load_capsules()

    while True:
        print("\n===== TIME CAPSULE =====")
        print("1. Create a capsule")
        print("2. View all capsules")
        print("3. Open a capsule")
        print("4. Next capsule to unlock")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_capsule()

        elif choice == "2":
            view_capsules()

        elif choice == "3":
            open_capsule()

        elif choice == "4":
            next_capsule()

        elif choice == "5":
            save_capsules()
            print("Thank you for using Time Capsule!")
            break

        else:
            print("Invalid choice! Please try again.")


# Run the program
if __name__ == "__main__":
    main()
