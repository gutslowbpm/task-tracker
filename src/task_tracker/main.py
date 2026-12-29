"""Task Tracker CLI - Command line task managment tool"""

import sys
import json
from pathlib import Path
from datetime import datetime

# Constants
TASKS_FILE = Path("tasks.json")

def main() -> None:
    """Application entry point."""

    actions = ['add', 'update', 'delete', 'mark-in-progress', 'mark-done', 'list']


    if len(sys.argv) < 2:
        print("Format invalid. task-tracker need an action")
        return

    action = sys.argv[1].lower()
    description = sys.argv[2].lower()

    if action not in actions:
        print("Actions available: 'add', 'update', 'delete', 'mark-in-progress', 'mark-done', 'list'.")
        return

    if action == "add":
        if len(sys.argv) != 3: 
            print("Error: formato invalido. Use: task-tracker add 'Tarefa'")
            return
        if description.strip() == "":
            print("Error: descrição vazia")
            return
        
        # garante que o arquivo json existe e que não esteja vazio
        if not TASKS_FILE.exists() or TASKS_FILE.stat().st_size == 0:
            with open(TASKS_FILE, "w") as file:
                file.write("[]")

        # Padrão: Read-Modify-Write
        # Le e carrega
        with open(TASKS_FILE, 'r') as file:
            tasks = json.load(file)
        # Modifica os dados carregados
        ids = [task["id"] for task in tasks]
        now_time = datetime.now().isoformat(timespec="seconds")
        task = {
                    "id": max(ids, default=0) + 1,
                    "description": description,
                    "status": "todo",
                    "createdAt": now_time, 
                    "updatedAt": now_time
                }
        tasks.append(task)
        # escreva os dados no arquivo
        with open(TASKS_FILE, 'w') as file:
            json.dump(tasks, file, indent=4, ensure_ascii=False)

        print(f"Output: Task added successfully (ID: {task["id"]})")

    elif action == 'update':
        pass
    elif action == 'delete':
        pass
    elif action == 'mark-in-progress':
        pass
    elif action == 'mark-done':
        pass
    elif action == 'list':
        pass


if __name__ == "__main__":
    main()