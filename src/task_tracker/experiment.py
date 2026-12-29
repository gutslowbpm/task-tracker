from datetime import datetime
import json

now = datetime.now().isoformat()

print(type(now))

task = {
    "id": 1,
    "description": "Estudar Filosofia",
    "CreatedAt": now,
    "UpdatedAt": now
}

with open("teste.json", "w") as file:
    json.dump(task, file, indent=4)
