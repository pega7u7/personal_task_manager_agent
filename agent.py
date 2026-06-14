from news import get_market_news
from ai_helper import (
    analyze_message,
    parse_response
)
from task_manager import (
    add_task,
    view_tasks,
    complete_task,
    delete_task
)

def process_command(command):

    command = command.lower()

    if command.startswith("add task"):

        task = command.replace(
            "add task",
            ""
        ).strip()

        add_task(task)

        return "Task added!"

    elif command == "show tasks":

        view_tasks()

    elif command.startswith("complete task"):

        try:

            number = int(
                command.split()[-1]
            )

            complete_task(number)

        except:

            print("Invalid task number.")

    elif command.startswith("delete task"):

        try:

            number = int(
                command.split()[-1]
            )

            delete_task(number)

        except:

            print("Invalid task number.")
    elif command == "market news":

        get_market_news()
    else:

        print("Sorry, I don't understand.")


def process_ai_command(user_message):

    result = analyze_message(user_message)

    print(result)

    intent, task = parse_response(result)

    if intent == "ADD_TASK":

        add_task(task)

        return "Task added!"

    elif intent == "SHOW_TASKS":

        view_tasks()

        return "Tasks displayed."

    elif intent == "MARKET_NEWS":

        get_market_news()

        return "Market news displayed."

    else:

        return f"Intent recognised: {intent}"