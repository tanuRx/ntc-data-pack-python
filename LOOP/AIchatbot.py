print("-"*30)
print("-"*6,"welcome to CHAT GPT","-"*5,sep="")
print("-"*30)
while True:
    message=input("User:").lower()
    if "your name" in message:
        print("Hello,I am CHAT GPT 4.0")
    elif "old are you" in message:
        print("I am just created right now.")
    elif "about yourself" in message:
        print("I am a chatbot.")
    elif "the weather" in message:
        print("it's too cold by the way")
    elif "sing or dance" in message:
        print("i am sorry .i'm paralysed")
    elif "favourite colour" in message:
        print("i am color blind . so sorry")
    elif "python" in message:
        print("it is very poisonous snake in reptiles")
        print("it is a intrepreter based programming language")
    elif "Tanuja Rajbanshi" in message:
        print("yes sure . as far as i have known ,she is a brilliant student.")
    elif "gautam buddha" in message:
        print("symbol of peace")
    elif "thank you" in message or "bye" in message or "exit" in message or "stop" in message:
        print("Thank you for using.")
        break
else:
        print("Sorry,i am not capable to answer this")