import random
import re
from datetime import datetime
botname="AyaanGPT"
response={"Greetings":[
    "Hello! How can I help you today",
    "Hello! How are you today?",
    "Hi there! What are you up to today?",
    "Hey there! Nice to meet you! I hope that you are having a fantastic day!"
],
"Goodbye":[
    "Goodbye! See you later!",
    "Bye I hope we meet again!",
    "See you! Have a Great Day!",
    "Goodbye! I hope you have a wonderful day!",
    "Alright then, It was nice meeting you. Bye!"
],
"Name":[
    f"My name is {botname}. What about your's?",
    f"I am the one and only {botname}, created by my founder, Ayaan Ahmed",
    f"I am the wonderful {botname}",
    f"I'm glad you asked! My name is {botname}"
],
"time":[
    f"The current time is {datetime.now().strftime('%H:%M:%S')}",
    f"The time is currently {datetime.now().strftime('%H:%M:%S')}",
    f"I am glad you asked me right now the time is {datetime.now().strftime('%H:%M:%S')}",
    f"The current time in the UK, BST, GMT(+1:00) is {datetime.now().strftime('%H:M:%S')}"
],
"date":[
    f"Today's date is {datetime.now().strftime('%B %d,%Y')}",
    f"It's {datetime.now().strftime('%A,%B %d,%Y')}"
],
"Help":[
    "I would love to help! I can answer all basic questions.",
    "Ok! What would you like help on",
    "Sure thing! Afterall, it's the thing I do!"
],
"Default":[
    "Sorry I cannot answer this question.",
    "Thanks for sharing that with me but sadly I do not have the feature to respond to this question yet.",
    "Unfortunately, I am not programmed to answer this question.",
    "I am not able to respond to this, Please try asking something else"
]}
Userresponce={"Greetings":r"\b(Hello|Hi|Good Afternoon|Yo|Good Morning|Good Evening)\b",
             "Name":r"\b(What's your name|What is your name|Who are you|Do you have a name?|What shall I call you?|What were you named?)\b",
             "Goodbye":r"\b(Bye|Goodbye|See you later|Cya|I need to go now|Thanks for the help! Bye)\b",
             "time":r"\b(What's the time|What time is it?|What is the time|What is the current time|I would like to know the time|whats the time)\b",
             "date":r"\b(What day is it today|What is the date|What day is it|What is the current date)\b",
             "Help":r"\b(I want some help|Can you help me?|I need help|I need some answers to my questions|Can you help?)\b"}
def getresponse(Userinput):
    Userinput=Userinput.lower().strip()
    if not Userinput:
        return "Please ask me something"
    for i, pattern in Userresponce.items():
       if re.search(pattern,Userinput,re.IGNORECASE):
           if i=="time":
               timeresponses=[
                f"The current time is {datetime.now().strftime('%H:%M:%S')}",
                f"The time is currently {datetime.now().strftime('%H:%M:%S')}",
                f"I am glad you asked me right now the time is {datetime.now().strftime('%H:%M:%S')}",
                f"The current time in the UK, BST, GMT(+1:00) is {datetime.now().strftime('%H:M:%S')}"]
               return random.choice(timeresponses)
           elif i=="date":
            dateresponses=[
              f"Today's date is {datetime.now().strftime('%B %d,%Y')}",
              f"It's {datetime.now().strftime('%A,%B %d,%Y')}"]
            return random.choice(dateresponses)
           else:
              return random.choice(response[i])
    return random.choice(response["Default"])
def getbotname():
   return botname



                        