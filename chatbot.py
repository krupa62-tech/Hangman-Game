# Basic Rule-Based Chatbot

# Function for chatbot response
def chatbot_response(user_input):
    
    # Convert input to lowercase for easy matching
    user_input = user_input.lower()

    # Predefined responses
    if user_input == "hello":
        return "Hi!"

    elif user_input == "how are you":
        return "I'm fine, thanks!"

    elif user_input == "bye":
        return "Goodbye! Have a nice day."

    elif user_input == "what is your name":
        return "I am a simple chatbot."

    elif user_input == "help":
        return "You can say: hello, how are you, bye"

    else:
        return "Sorry, I don't understand that."


# Main chatbot loop
print("=== Welcome to Basic Chatbot ===")
print("Type 'bye' to exit the chat.")

while True:
    
    # Take input from user
    user_message = input("You: ")

    # Get chatbot reply
    response = chatbot_response(user_message)

    # Print chatbot response
    print("Bot:", response)

    # Exit condition
    if user_message.lower() == "bye":
        break