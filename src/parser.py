from src.models import Task, Resource


def load_tasks(file_path: str) -> list[Task]:
    tasks: list[Task] = []

    with open(file_path, "r", encoding="utf-8") as file:
        lines = file.readlines()

    for line in lines:
        clean_line = line.strip()

        if not clean_line:
            continue

        parts = [part.strip() for part in clean_line.split(",")]

        task_id = parts[0]
        duration = int(parts[1])
        category = parts[2]

        tasks.append(Task(task_id=task_id, duration=duration, category=category))

    return tasks


def load_resources(file_path: str) -> list[Resource]:
    resources: list[Resource] = []

    with open(file_path, "r", encoding="utf-8") as file:
        lines = file.readlines()

    for line in lines:
        clean_line = line.strip()

        if not clean_line:
            continue

        parts = [part.strip() for part in clean_line.split(",")]

        resource_id = parts[0]
        categories = parts[1:]

        resources.append(Resource(resource_id=resource_id, categories=categories))

    return resources