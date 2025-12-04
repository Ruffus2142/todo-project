# main.py

# Simple TODO Manager


def add_task(tasks, task):
    tasks.append(task)
    return tasks

def remove_task(tasks, task):
    if task in tasks:
        tasks.remove(task)
    return tasks

def show_tasks(tasks):
    for i, t in enumerate(tasks, 1):
        print(f"{i}. {t}")

if __name__ == "__main__":
    todo = []
    todo = add_task(todo, "Вивчити Git")
    todo = add_task(todo, "Зробити коміт")
    show_tasks(todo)
    todo = remove_task(todo, "Вивчити Git")
    show_tasks(todo)
