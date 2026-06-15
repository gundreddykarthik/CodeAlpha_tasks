
#   Basic Chatbot


def get_response(user_input: str) :
    
    text = user_input.strip().lower()

    # Greetings
    if text in ["hello", "hi", "hey"]:
        return "Hi there!  How can I help you today?"

    # How are you
    elif text in ["how are you", "how are you?", "how r u", "how do you do"]:
        return "I'm doing great, thanks for asking!  What about you?"

    # What's your name
    elif text in ["what is your name", "what's your name", "who are you"]:
        return "I'm CodeBot — your friendly rule-based chatbot!"

    # What can you do
    elif text in ["what can you do", "help", "what do you do"]:
        return (
            "I can answer simple questions! Try saying:\n"
            "  • hello / hi\n"
            "  • how are you\n"
            "  • what is your name\n"
            "  • tell me a joke\n"
            "  • what time is it\n"
            "  • bye"
        )

    # Joke
    elif text in ["tell me a joke", "joke", "say something funny"]:
        return "Why do programmers prefer dark mode? Because light attracts bugs!"

    # Time
    elif text in ["what time is it", "time", "current time"]:
        from datetime import datetime
        now = datetime.now().strftime("%I:%M %p")
        return f"The current time is {now}"

    # Date
    elif text in ["what is today's date", "date", "today's date", "what day is it"]:
        from datetime import datetime
        today = datetime.now().strftime("%A, %B %d, %Y")
        return f"Today is {today} "

    # Thank you
    elif text in ["thanks", "thank you", "thank you!", "thanks!"]:
        return "You're welcome! "

    # Goodbye
    elif text in ["bye", "goodbye", "see you", "exit", "quit", "later"]:
        return "Goodbye!  Have a wonderful day!"

    # Unknown input
    else:
        return "Hmm, I'm not sure how to respond to that  Type 'help' to see what I can do!"


def main():
    
    print(" ==== Welcome to Chatbot! ====") 

    
    while True:
        try:
            user_input = input("\nYou: ").strip()

            if not user_input:
                print("Bot: Please type something! ")
                continue

            response = get_response(user_input)
            print(f"Bot: {response}")

            # Exit condition
            if user_input.strip().lower() in ["bye", "goodbye", "exit", "quit", "see you", "later"]:
                break

        except KeyboardInterrupt:
            print("\nBot: Goodbye! ")
            break


if __name__ == "__main__":
    main()