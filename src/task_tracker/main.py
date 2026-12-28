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
    if action not in actions:
        print("Actions available: 'add', 'update', 'delete', 'mark-in-progress', 'mark-done', 'list'.")
        return

    if action == "add":
        if len(sys.argv) != 3: 
            print("Error: formato invalido. Use: task-tracker add 'Tarefa'")
            return
        description = sys.argv[2]
        if description.strip() == "":
            print("Error: descrição vazia")
            return
        
        print("Tarefa aceita")

        task = {
            "id": 3,
            "description": sys.argv[2],
            "status": "todo",
            "createdAt": "", #TODO: criar hora automaticamente
            "updatedAt": "", #TODO: atualizar automaticamente
        }
        # garante que o arquivo json existe e que não esteja vazio
        if not TASKS_FILE.exists() or TASKS_FILE.stat().st_size == 0:
            with open("tasks.json", "w") as file:
                file.write("[]")

        # Padrão: Read-Modify-Write
        # Le e carrega
        with open(TASKS_FILE, 'r') as file:
            tasks = json.load(file)
        # Modifica os dados carregados
        tasks.append(task)
        # escreva os dados no arquivo
        with open(TASKS_FILE, 'w') as file:
            json.dump(tasks, file, indent=4)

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