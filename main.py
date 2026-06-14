from agent import process_ai_command

print("Personal Task Manager Agent")
print("Type 'exit' to quit.")

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":

        print("Goodbye!")

        break

    process_ai_command(user_input)