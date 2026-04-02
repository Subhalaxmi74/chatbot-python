#Command Line Interface Chatbot

def chatbot():
    print("\n Hello! I'm a Simple chatbot")
    while (True):
        user=input("").lower().strip()
        if user in ['hi', 'hello', 'hey',]: 
            print("Hi! How can I help you ?")
        elif user in ['how are you', 'how are you ?']:
            print("I'm doing great, thanks for asking! How about you?")
        elif user in ['good morning']:
            print("Good Morning! How can i assist you ?")
        elif user in ['name', 'your name', 'what is your name', 'who are you']: 
            print("I'm a rule-based chatbot built with python by Soumya")
        elif user in ['help', 'need help', 'help me']: 
            print("I'd happy to help you")
        elif user in ['what can you do', 'whats your job', 'what u do']: 
            print("I can respond to greetings and basic questions")
        elif user in['bye', 'good bye', 'thanks', 'thank you']:
            print("Nice to meet you! Have a great day....")
            break
        else:
            print("Sorry, I don't understand that")
chatbot()