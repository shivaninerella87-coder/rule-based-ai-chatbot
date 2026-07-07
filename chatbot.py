from responses import responses
from datetime import datetime

print("="*50)
print("RULE-BASED AI CHATBOT")
print("="*50)
print("Type 'bye', 'exit' or 'quit' to stop.\n")

while True:

    user_input = input("You : ")

    clean_input = user_input.lower().strip()

    if clean_input in ["bye", "exit", "quit"]:
        print("Bot :", responses.get(clean_input))
        print("Chat Closed.")
        break

    elif clean_input == "time":
        print("Bot :", datetime.now().strftime("%I:%M:%S %p"))

    elif clean_input == "date":
        print("Bot :", datetime.now().strftime("%d-%m-%Y"))

    else:

        reply = responses.get(
            clean_input,
            "Sorry! I don't understand that."
        )

        print("Bot :", reply)