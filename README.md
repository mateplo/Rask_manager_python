# CLI Task Manager

Gestionnaire de tâches en ligne de commande (exo Day4).

## Lancer

Depuis ce dossier :

```bash
python -m task_manager.cli add "Acheter du lait" --priority high
python -m task_manager.cli list
python -m task_manager.cli delete 1
```

Les tâches sont dans `tasks.json`. Pour changer de fichier :

```bash
export TASKS_FILE_PATH=mes_taches.json    # PowerShell : $env:TASKS_FILE_PATH = "mes_taches.json"
```

Les logs vont dans `logs/task_manager.log`.

## Tests

```bash
python -m unittest discover tests
```
