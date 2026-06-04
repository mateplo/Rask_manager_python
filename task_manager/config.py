import os

# Configuration management for the CLI Task Manager.
# The tasks file can be overridden with the TASKS_FILE_PATH environment variable.
DEFAULT_TASKS_FILE = "tasks.json"
DEFAULT_PRIORITY = "medium"


def get_tasks_file():
    return os.getenv("TASKS_FILE_PATH", DEFAULT_TASKS_FILE)
