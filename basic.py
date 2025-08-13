# chatbot.py

def reply(text):
    t = text.lower().strip()

    if "hello" in t or "hi" in t:
        return "Hello! How can I help you today?"
        
    elif "your name" in t:
        return "I'm your friendly chatbot 🤖"
        
    elif "who made you" in t or "created you" in t:
        return "I was created by a developer using Python."
        
    elif "weather" in t:
        return "I can't check the weather, but I can talk about other things!"
        
    elif "bye" in t:
        return "Bye! Have a nice day."
        
    else:
        return "Sorry, I don't understand that. Please try asking something else."

def main():
    print("Chatbot: Hello! I'm a simple rule-based chatbot. You can say 'hi', ask 'what's your name', or say 'bye'.")
    while True:
        user_input = input("You: ")
        response = reply(user_input)
        print(f"Chatbot: {response}")
        
        if "bye" in user_input.lower():
            break

if __name__ == "__main__":
    main()