"""Task Tracker CLI - Command line task managment tool"""

import sys
import json
from pathlib import Path
from datetime import datetime

# Constants
TASKS_FILE = Path("tasks.json")

def initialize_file() -> None:
    # garante que o arquivo json existe e que não esteja vazio
    if not TASKS_FILE.exists() or TASKS_FILE.stat().st_size == 0:
        with open(TASKS_FILE, "w") as file:
            file.write("[]")


def load_tasks() -> list:
    with open(TASKS_FILE, 'r') as file:
        tasks = json.load(file)
    return tasks


def save_tasks(tasks: list) -> None:
    with open(TASKS_FILE, 'w') as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)

def main() -> None:
    """Application entry point."""

    if len(sys.argv) < 2:
        print("Format invalid. task-tracker need an action")
        return

    

    action = sys.argv[1].lower()

    actions = ['add', 'update', 'delete', 'mark-in-progress', 'mark-done', 'list']

    if action not in actions:
        print("Actions available: 'add', 'update', 'delete', 'mark-in-progress', 'mark-done', 'list'.")
        return

    initialize_file()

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
        # carrega os dados
        tasks = load_tasks()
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
        save_tasks(tasks)

        print(f"Output: Task added successfully (ID: {task["id"]})")

    # feat: list
    elif action == 'list':
        all_tasks = load_tasks()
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
        if len(sys.argv) != 3:
            print(f"arguments invalid delete need an unique id task. example task-cli delete 1 ")
            return

        try:
            task_id = int(sys.argv[2])
        except ValueError:
                print("Id need an int number")
                return
        if task_id <= 0:
            print("Task id need an positive number")
            return
        tasks = load_tasks()
        tasks_filtered = [task for task in tasks if task_id != task["id"]]
        if len(tasks) != len(tasks_filtered):
            save_tasks(tasks_filtered)
            print(f"Output: Task deleted successfully (ID: {task_id})")
        else:
            print(f"Task {task_id} not find.")


        
    elif action == 'update':
        if len(sys.argv) != 4:
            print("Error: format invalid. Example: task-cli update 1 'New task'")
            return
        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("input an id valid.")
            return
        if task_id <= 0:
            print("id not be negative.")
            return
        
        new_description = sys.argv[3]
        if new_description.strip() == "":
            print("description not be null.")
            return

        tasks = load_tasks()
        
        for task in tasks:
            if task["id"] == task_id:
                time_now = datetime.now().isoformat(timespec="seconds")
                task["description"] = new_description
                task["updatedAt"] = time_now
                save_tasks(tasks)
                print(f"Output: Task {task_id} updated successfuly!")
                return
        print("Task not find.")
        return
    
    elif action == 'mark-in-progress' or action == 'mark-done':
        if len(sys.argv) != 3:
            print('Error: invalid arguments. example task-cli mark-done 1')
            return

        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("id need an integer")
            return
        if task_id <= 0:
            print("id not be negative")
            return

        tasks = load_tasks()

        for task in tasks:
            if task["id"] == task_id:
                status_map = {
                    "mark-done" : "done",
                    "mark-in-progress": "in-progress"
                }
                new_status = status_map[action]
                time_now = datetime.now().isoformat(timespec="seconds")
                task["status"] = new_status
                task["updatedAt"] = time_now
                save_tasks(tasks)
                print(f"Output: Task {task_id} updated successfuly!")
                return
        print("Task not found.")
        return


if __name__ == "__main__":
    main()