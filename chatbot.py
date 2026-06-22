print("Chatbot: Hello! I am a simple chatbot.")
print("Type 'bye' to exit.\n")
while True:
    user = input("You: ").lower()

    if user == "hello" or user == "hi":
        print("Chatbot: Hi! How are you?")
    
    elif user == "how are you":
        print("Chatbot: I am fine. Thank you!")
    
    elif user == "what is your name":
        print("Chatbot: My name is SimpleBot.")
    
    elif user == "bye":
        print("Chatbot: Goodbye! Have a nice day.")
        break
    
    else:
        print("Chatbot: Sorry, I don't understand that.")
