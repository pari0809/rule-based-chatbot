# RULE BASED AI PYTHON CHATBOT

import datetime
import time

name = input("welcome , enter yor name : ")
presentHour = datetime.datetime.now().hour

if 5 <= presentHour <= 11:
    print("Good Morning" , name)
elif 11 <= presentHour <=17:
    print("Good Afternoon" , name)
elif 17 <= presentHour <= 20:
    print("Good Evening" , name)
else:
    print("good Night" , name)

print("Namaste! Welcome to your buddy chatbot")
print("you can ask me basic question , Type 'bye' to exit")

# chatbot memory creation [dictionary of responses]

responses = {
    "hello": "Hi, welcome. how can i help you?",
    "how r u": "i am fine. thanku",
    "who r u": "i am smart AI chatbot",
    "motivate me": "keep going. every bug of your project makes u better",
    "happy": "great to hear that",
}

# method/function to get response of chatbot

def getResponseBot(userQuestion):
    userQuestion= userQuestion.lower()
    for eachKey in responses:
        if eachKey in userQuestion:
            return responses[eachKey]

    return "I am not able to tell that yet . i will learn that soon."

# take user input

while True:
    userInput = input("please ask ur question:")
    reply = getResponseBot(userInput)

    if "bye" in userInput.lower():
        print("Good Bye")
        break

    print(reply)