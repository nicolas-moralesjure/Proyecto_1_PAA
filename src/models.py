from dataclasses import dataclass


@dataclass
class Task:
    task_id: str
    duration: int
    category: str


@dataclass
class Resource:
    resource_id: str
    categories: list[str]