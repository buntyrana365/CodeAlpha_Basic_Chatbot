# Basic Rule-Based Chatbot
# This program creates a simple text-based chatbot that responds to a few
# predefined messages using rule-based logic.


def chatbot():
    # Display a welcome message when the chatbot starts.
    print("Hello! I am CodeAlpha Bot. Type 'bye' to exit.")

    # Keep the chatbot running until the user types 'bye'.
    while True:
        # Read user input from the console.
        user_input = input("You: ").strip()

        # Convert the input to lowercase so the chatbot is case-insensitive.
        message = user_input.lower()

        # Use if-elif-else to choose the correct response.
        if message == "bye":
            print("Goodbye! Have a great day!")
            break
        elif message == "hello":
            print("Hi!")
        elif message == "how are you":
            print("I'm fine, thank you!")
        elif message == "what is your name":
            print("I'm CodeAlpha Bot.")
        elif message == "who created you":
            print("I was created using Python.")
        elif message == "help":
            print("You can say hello, ask how I am, or type bye to exit.")
        else:
            print("Sorry, I don't understand that.")


# Run the chatbot when the script is executed.
if __name__ == "__main__":
    chatbot()
