# ⏳ Time Capsule – Letters to Your Future Self

## 📌 About the Project

**Time Capsule – Letters to Your Future Self** is a menu-driven Python application that allows users to write and save messages for their future selves.

Users can create a digital time capsule by entering a title, personal message, and unlock date. The saved message remains locked until the selected date. Once the unlock date arrives, users can open and read their messages.

The main purpose of this project is to help users save their goals, memories, thoughts, and predictions and revisit them in the future.

## 🎯 Objectives

- To understand Object-Oriented Programming using classes and objects.
- To use lists and dictionaries for storing data.
- To perform date calculations and comparisons.
- To implement file handling for permanent data storage.
- To handle invalid inputs using exception handling.
- To develop a menu-driven Python application.

## ✨ Features

1. **Create a Capsule:** Create a capsule with a title, message, and unlock date.
2. **View All Capsules:** Display all saved capsules with their unlock dates and status.
3. **Open a Capsule:** Read the message only when the unlock date is reached.
4. **Next Capsule to Unlock:** Find the nearest upcoming locked capsule.
5. **Automatic Saving:** Save capsule details in a JSON file.
6. **Load Saved Capsules:** Retrieve previously saved capsules when the program starts.
7. **Input Validation:** Prevent empty titles, duplicate titles, past dates, and invalid date formats.
8. **Days Remaining:** Display the number of days left before a locked capsule can be opened.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Modules:**
  - `datetime` – Date handling and comparison.
  - `json` – Saving and loading capsule data.
- **Concepts:**
  - Classes and Objects
  - Lists and Dictionaries
  - Loops and Conditional Statements
  - Functions
  - File Handling
  - Exception Handling

## 📂 Project Structure

```text
Time_Capsule/
│
├── main.py
├── capsules.json
├── README.md
│
└── Screenshots/
    ├── main_menu.png
    ├── create_capsule.png
    ├── view_capsules.png
    ├── locked_capsule.png
    ├── next_capsule.png
    └── ready_capsule.png
```

## ▶️ How to Run the Project

**Step 1:** Clone the repository.

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

**Step 2:** Open the project folder in VS Code.

**Step 3:** Run the Python program.

```bash
python main.py
```

**Step 4:** Select an option from the menu and use the Time Capsule application.

## 📸 Screenshots

Add screenshots of your program execution in the `Screenshots` folder.

The screenshots should demonstrate:

- Main menu
- Creating a new capsule
- Viewing all capsules
- Opening a locked capsule
- Checking the next capsule to unlock
- Opening a ready capsule

## 🧪 Testing

The following test cases are used to check the application:

| Test Case | Expected Result |
|---|---|
| Create a capsule with valid details | Capsule sealed successfully |
| Enter an empty title | Error message displayed |
| Enter a duplicate title | Duplicate title rejected |
| Enter a past date | Past date rejected |
| Enter an invalid date format | Error message displayed |
| Enter today's date | Capsule becomes Ready |
| Enter a future date | Capsule remains Locked |
| Restart the application | Previously saved capsules are loaded |
| Open a locked capsule | Days remaining displayed |
| Open a ready capsule | Saved message displayed |

## 📚 Learning Outcomes

Through this project, I learned how to:

- Create and use classes and objects in Python.
- Store and manage data using lists and dictionaries.
- Work with dates using the `datetime` module.
- Read and write data using JSON file handling.
- Apply loops, conditions, and functions.
- Handle errors and invalid user inputs.
- Develop a practical menu-driven application.

## ⚠️ Limitation

The capsule lock works only within the Python application. The messages are stored as readable text in the JSON file. Anyone who opens the file can read the messages, so confidential or private information should not be stored.

## 👩‍💻 Author

**Python Mini Project – Mini Project 4**

## 📄 Project Information

- **Project Name:** Time Capsule – Letters to Your Future Self
- **Project Type:** Python Mini Project
- **Language:** Python
- **Category:** File Handling and Object-Oriented Programming

---

⭐ If you find this project useful, feel free to explore the source code and learn from it.
