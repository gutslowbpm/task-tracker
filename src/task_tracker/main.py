"""Task Tracker CLI - Command line task managment tool"""

import sys
import json
from pathlib import Path
from datetime import datetime

# Constants
TASKS_FILE = Path("tasks.json")

def main() -> None:
    """Application entry point."""

    if len(sys.argv) < 2:
        print("Format invalid. task-tracker need an action")
        return

    # garante que o arquivo json existe e que não esteja vazio
    if not TASKS_FILE.exists() or TASKS_FILE.stat().st_size == 0:
        with open(TASKS_FILE, "w") as file:
            file.write("[]")

    action = sys.argv[1].lower()

    actions = ['add', 'update', 'delete', 'mark-in-progress', 'mark-done', 'list']

    if action not in actions:
        print("Actions available: 'add', 'update', 'delete', 'mark-in-progress', 'mark-done', 'list'.")
        return

    # feat: add
    if action == "add":
        
        if len(sys.argv) != 3: 
            print("Error: formato invalido. Use: task-tracker add 'Tarefa'")
            return
        description = sys.argv[2]
        if description.strip() == "":
            print("Error: descrição vazia")
            return
        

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

    # feat: list
    elif action == 'list':
        with open(TASKS_FILE, 'r') as file:
            all_tasks = json.load(file)
        number_of_tasks = len(all_tasks)
        if number_of_tasks == 0:
            print("No task registered.")
            return
                    
        if len(sys.argv) == 2:

            print(f"Tasks Available: {number_of_tasks}\n")
            for task in all_tasks:
                print(f'Id: {task['id']}')
                print(f'Task: {task['description']}')
                print(f'Status: {task['status']}')
                print('-----------------------------')

        if len(sys.argv) == 3:
            status_task = sys.argv[2]
            if status_task not in ['todo', 'done', 'in-progress']:
                print('status of tasks invalid.')
                return
            
            tasks_filtered = [task for task in all_tasks
                              if task["status"] == status_task]
            number_of_tasks_filtered = len(tasks_filtered)
            print(f"Tasks Available: {number_of_tasks_filtered}\n" )
            for task in tasks_filtered:
                print(f'Id: {task['id']}')
                print(f'Task: {task['description']}')
                print(f'Status: {task['status']}')
                print('-----------------------------')

    elif action == 'delete':
        pass
    elif action == 'mark-in-progress':
        pass
    elif action == 'mark-done':
        pass
    elif action == 'update':
        pass


if __name__ == "__main__":
    main()