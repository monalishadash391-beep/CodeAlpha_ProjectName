# Function for chatbot replies
def chatbot():

    print("=== Simple Rule-Based Chatbot ===")
    print("Type 'bye' to end the chat")

    while True:

        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hi!")

        elif user == "how are you":
            print("Bot: I'm fine, thanks!")

        elif user == "bye":
            print("Bot: Goodbye!")
            break

        else:
            print("Bot: Sorry, I don't understand.")

# Function call
chatbot()