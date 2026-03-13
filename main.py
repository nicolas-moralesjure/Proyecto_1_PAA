import sys
from src.parser import load_resources, load_tasks

def main() -> None:
    if len(sys.argv) != 2:
        print("Uso: python main.py <makespan_objetivo>")
        return
    
    makespan_target = int(sys.argv[1])
    tasks = load_tasks("tareas.txt")
    resources = load_resources("recursos.txt")

    print("Programa iniciado correctamente")
    print(f"Makespan objetivo recibido: {makespan_target}")
    print()
    print("Tareas cargadas:")
    for task in tasks:
        print(task)

    print()
    print("Recursos cargados:")
    for resource in resources:
        print(resource)


if __name__ == "__main__":
    main()