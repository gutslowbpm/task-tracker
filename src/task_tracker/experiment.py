from pathlib import Path

TASKS_FILE = Path("tasks.json")

if not TASKS_FILE.exists():
    with open("tasks.json", "w") as file:
        file.write("[]")

print(TASKS_FILE.stat().st_size == 0)