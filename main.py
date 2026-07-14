from time import strftime
from file_manager import read_todos, write_todos
import FreeSimpleGUI as sg

CLOCK_REFRESH_MS = 1000


def show_warning(message):
    """Display a warning popup message."""
    sg.popup(message, title="Warning")


def show_success(message):
    """Display a success popup message."""
    sg.popup(message, title="Success")


def update_datetime():
    """Update the date and time displayed in the window."""
    window["datetime"].update(
        strftime("%b %d, %Y %H:%M:%S")
    )


def refresh_ui():
    """Save todos and refresh the GUI."""
    write_todos(todos)
    window["todos"].update(values=todos)
    window["todo"].update(value="")


todos = read_todos()

sg.theme("LightGray")
layout = [
    [sg.Text(key="datetime", text_color="black")],
    [sg.Text(text_color="black", text="Type in a to-do")],
    [sg.Input(text_color="white", key="todo"), sg.Button("Add", key='add')],
    [sg.Listbox(key="todos", values=todos, enable_events=True, size=(45, 10)),
     sg.Button("Edit", key='edit'),
     sg.Button("Complete", key='complete')],
    [sg.Button("Exit", key='exit')]
]

window = sg.Window("My Todo App", layout, finalize=True)

# Display the current date and time before entering the event loop.
update_datetime()

# Main event loop
while True:
    event, values = window.read(timeout=CLOCK_REFRESH_MS)
    # print(f"Event : {event}")
    # print(f"Values: {values}")
    if event in (sg.WINDOW_CLOSED, "exit"):
        break

    match event:
        case 'todos':
            if values["todos"]:
                selected_todo = values["todos"][0]
                window["todo"].update(value=selected_todo)

        case "add":
            todo = values["todo"].strip()
            if not todo:
                show_warning("Todo cannot be empty.")
                continue
            if todo in todos:
                show_warning("This todo already exists. Try again.")
                continue
            todos.append(todo)
            refresh_ui()
            show_success(f"Todo '{todo}' added successfully.")

        case "edit":
            updated_todo = values["todo"].strip()
            if not values['todos']:
                show_warning("Please select a todo first.")
                continue
            if not updated_todo:
                show_warning("Todo cannot be empty.")
                continue
            selected_todo = values["todos"][0]
            index = todos.index(selected_todo)
            if selected_todo == updated_todo:
                show_warning("No changes were made.")
                continue
            if updated_todo in todos:
                show_warning("This todo already exists. Try again.")
                continue
            todos[index] = updated_todo
            refresh_ui()

        case "complete":
            if not values['todos']:
                show_warning("Please select a todo first.")
                continue

            selected_todo = values["todos"][0]
            index = todos.index(selected_todo)

            completed_todo = todos.pop(index)
            refresh_ui()
            show_success(f"'{completed_todo}' completed!")

    update_datetime()

window.close()