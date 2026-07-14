FILEPATH = 'todos.txt'


def read_todos(filepath=FILEPATH):
    """Return all todos from the storage file."""

    try:
        with open(filepath, "r") as file:
            raw_todos = file.readlines()
            formatted_todos = [todo.rstrip('\n') for todo in raw_todos]
            return formatted_todos

    except FileNotFoundError:
        with open(filepath, "w"):
            pass

        return []


def write_todos(todos, filepath=FILEPATH):
    """Save the todo list to the storage file."""
    with open(filepath, 'w') as file:
        todos_to_write = [todo + '\n' for todo in todos]
        file.writelines(todos_to_write)