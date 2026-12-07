print("welcome to python chatpot!")
print("type 'bye' to exit.")
while True:
    user = input ("you:").lower()
    if user=="hello":
        print("bot:Hi!")
    elif user=="how are you":
        print("bot:iam fine,thanks!")
    elif user=="what is your name":
        print("bot:i am python chatpot!")
    elif user=="good morning":
         print("bot:good morning! have a nice day!")  
    elif user=="bye":
         print("bot:goodbye!")     
         break
    else:
        print("bot:sorry, i don't understand.")                 
