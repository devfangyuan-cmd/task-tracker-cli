import json
from datetime import datetime
import sys
import os

def json_read():
    if os.path.exists("tasks.json"):
        with open("tasks.json", "r") as file:
            tasks = json.load(file)
        return tasks
    else:
        return {"tasks": []}

def json_write(tasks):
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)

def add_task(task):
    time = datetime.now()
    tasks = json_read()

    new_task = {
        "id": len(tasks["tasks"]) + 1,
        "description": task,
        "status": "todo",
        "createdAt": time.isoformat(),
        "updatedAt": time.isoformat()
    }

    tasks["tasks"].append(new_task)

    json_write(tasks)

def list_tasks(status=None):
    tasks = json_read()

    found_status = False

    if not tasks["tasks"]:
        print("No tasks found")
    else:   
        for task in tasks["tasks"]:
            if status is None:
                print(f"Task number: {task['id']} \nYour task is to {task['description']} \nStatus of task: {task['status']}")
            elif status == task["status"]:
                found_status = True
                print(f"Task number: {task['id']} \nYour task is to {task['description']} \nStatus of task: {status}")

    if status is not None:
        if found_status:
            pass
        else:
            print(f"No task {status} found")
                
def update_status(id_num, new_status):
    tasks = json_read()

    time = datetime.now()
    found = False

    for task in tasks["tasks"]:
        if task["id"] == id_num:
            found = True
            task["status"] = new_status
            task["updatedAt"] = time.isoformat()

    if found:
        print("Task updated")
    else:
        print("Task is not found")

    json_write(tasks)


def delete_task(id_num):

    tasks = json_read()

    old_length = len(tasks["tasks"])
    new_list = [task for task in tasks["tasks"] if task["id"] != id_num]
    new_length = len(new_list) 

    tasks["tasks"] = new_list

    if new_length < old_length:
        print("Task deleted")
    else:
        print("task not found")    

    json_write(tasks)

if sys.argv[1] == "add":
    add_task(sys.argv[2])
elif sys.argv[1] == "list":
    if len(sys.argv) == 3:
        list_tasks(sys.argv[2])
    else:
        list_tasks()
elif sys.argv[1] == "update-status":
    update_status(int(sys.argv[2]), sys.argv[3])
elif sys.argv[1] == "delete":
    delete_task(int(sys.argv[2]))
else:
    print("Unknown comand")