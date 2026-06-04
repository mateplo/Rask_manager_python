import os
import tempfile
import unittest

# Point the task manager at a temporary file BEFORE importing core,
# so tests never touch the real tasks.json.
_tmp = tempfile.NamedTemporaryFile(suffix=".json", delete=False)
_tmp.close()
os.environ["TASKS_FILE_PATH"] = _tmp.name

from task_manager import core  # noqa: E402
from task_manager.core import add_task, load_tasks, delete_task  # noqa: E402


class TestTaskManager(unittest.TestCase):
    def setUp(self):
        # Start each test from an empty task file.
        core.save_tasks([])

    @classmethod
    def tearDownClass(cls):
        os.remove(_tmp.name)

    def test_add_task(self):
        task = add_task("Write unit tests", "high")
        tasks = load_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["description"], "Write unit tests")
        self.assertEqual(tasks[0]["priority"], "high")
        self.assertEqual(task["id"], 1)

    def test_delete_task(self):
        task = add_task("Task to delete", "low")
        self.assertTrue(delete_task(task["id"]))
        self.assertEqual(load_tasks(), [])

    def test_delete_missing_task(self):
        self.assertFalse(delete_task(999))


if __name__ == "__main__":
    unittest.main()
