# ⏳ Time Capsule – Letters to Your Future Self

## 📌 About the Project

A Python-based command-line vault that lets you seal personal notes, goals, and predictions behind future unlock dates using JSON persistence and date-driven access controls.

🔍 OverviewChronoVault is an interactive, console-driven journaling utility built around delayed gratification. Rather than storing ordinary notes, users compose messages assigned to a specific future release date. Until the system clock reaches that target date, the application keeps the contents sealed—displaying a live countdown of remaining days while automatically persisting all records across sessions.

🎯 Core ObjectivesObject-Oriented Modeling: Encapsulate capsule attributes, lock states, and countdown calculations within structured Python classes.Data Serialization: Maintain a persistent local vault by serializing lists and dictionaries into JSON format.Temporal Logic: Compute date deltas and validate unlock thresholds using Python's datetime module.Defensive Input Handling: Guard against malformed date strings, past dates, blank titles, and duplicate entries using structured exception handling.Interactive CLI Architecture: Provide a clean, menu-driven terminal workflow for managing sealed and unlocked entries.

⚡ Functional CapabilitiesFeatureDescriptionSeal New CapsuleRecords a unique title, personal message, and target unlock date (YYYY-MM-DD).Vault InventoryLists all stored capsules alongside their scheduled unlock dates and current status (Locked vs. Ready).Unlock & ReadEvaluates the current date against the target date; reveals the message if ready, or reports exact days remaining if still sealed.Upcoming Release TrackerScans all locked entries to highlight the capsule closest to its unlock date.Auto-Sync StorageAutomatically writes updates to capsules.json and reloads existing vaults on startup.Strict ValidationRejects empty titles, duplicate capsule names, past unlock dates, and invalid date formats.

🧰 Tech StackLanguage: Python 3.xStandard Library Modules:datetime (Date parsing, comparisons, and countdown deltas)json (Structured file serialization and deserialization)Programming Paradigms: Object-Oriented Programming (OOP), File I/O, Exception Handling

📁 Directory LayoutPlaintextChronoVault-Time-Capsule/
│
├── main.py              # CLI menu loop, Capsule class, and vault management logic
├── capsules.json        # Auto-generated JSON storage for sealed messages
├── README.md            # Project documentation
│
└── Screenshots/         # Execution captures demonstrating core workflows
    ├── main_menu.png
    ├── create_capsule.png
    ├── view_capsules.png
    ├── locked_capsule.png
    ├── next_capsule.png
    └── ready_capsule.png

🚀 Quick Start
1. Clone the RepositoryBashgit clone YOUR_GITHUB_REPOSITORY_LINK
cd ChronoVault-Time-Capsule
2. Run the ApplicationEnsure Python 3 is installed, then launch the CLI from your terminal or VS Code:Bashpython main.py

🧪 Validation & Test MatrixThe application enforces strict data integrity rules verified against the following scenarios:ScenarioSystem BehaviorValid capsule detailsCapsule is sealed and written to capsules.json.Blank title inputRejected with a prompt requiring a non-empty title.Duplicate title inputBlocked to prevent overwriting existing vault entries.Past unlock dateRejected; target date must be today or in the future.Malformed date formatCaught via exception handling with format guidance (YYYY-MM-DD).Target date set to todayCapsule initializes in a Ready state and can be opened immediately.Target date in the futureCapsule initializes as Locked until the scheduled date arrives.Application restartExisting entries are automatically restored from capsules.json.Attempting to open a locked entryAccess denied; displays exact number of days remaining.Attempting to open a ready entryDisplays the full stored message.

⚠️ Security & Storage NoteTime locks are enforced solely at the application layer. Because records are saved as plain-text JSON inside capsules.json, anyone with direct file access can inspect the raw contents. Avoid storing sensitive passwords or confidential data.

🧠 Concepts DemonstratedClasses & Objects: Designing cohesive data models with custom methods for status evaluation.Persistent File I/O: Reading and writing structured JSON data safely across program executions.Date Arithmetic: Calculating timedelta differences between date.today() and scheduled release dates.Input Sanitization: Preventing runtime crashes from bad user input using try-except blocks.

📌 Project MetadataTitle: ChronoVault: Digital Time Capsule CLILanguage: Python 3 (Standard Library)Focus Areas: Object-Oriented Programming, Date Arithmetic, JSON PersistenceAuthor: Python Mini Project – Mini Project 4
