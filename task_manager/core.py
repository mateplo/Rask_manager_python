import json
import os

from task_manager.logger import setup_logger
from task_manager.config import DEFAULT_PRIORITY

TASKS_FILE = os.getenv("TASKS_FILE_PATH", "tasks.json")
logger = setup_logger()


def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        logger.warning("Could not read %s, starting with an empty list", TASKS_FILE)
        return []


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)


def add_task(description, priority=DEFAULT_PRIORITY):
    tasks = load_tasks()
    task_id = max((task["id"] for task in tasks), default=0) + 1
    task = {"id": task_id, "description": description, "priority": priority}
    tasks.append(task)
    save_tasks(tasks)
    logger.info("Added task %s: %s (priority=%s)", task_id, description, priority)
    return task


def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
    for task in tasks:
        print(f"[{task['id']}] {task['description']} (priority: {task['priority']})")
    logger.info("Listed %s task(s)", len(tasks))
    return tasks


def delete_task(task_id):
    tasks = load_tasks()
    remaining = [task for task in tasks if task["id"] != task_id]
    if len(remaining) == len(tasks):
        logger.warning("No task found with id %s", task_id)
        print(f"No task found with id {task_id}.")
        return False
    save_tasks(remaining)
    logger.info("Deleted task %s", task_id)
    return True
