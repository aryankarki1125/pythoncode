command=""
started= False
while command.lower() != "quit": 
    command=input("Enter a command> ").lower()
   
    if command=="start" :
        if started:
            print("Car already started!")
        else:
             print("Car started...Ready to go!")
             started = True  
    elif command=="stop":
        if not started:
            print("Car already stoped!")
        else:
             print("Car stoped...!")
             started = False  
    elif command=="help":
        print("""
              start - to start a car
              stop - to stop the car
              quit - to quit
""")
    elif command=="quit":
        break
    else:
        print("I don't understand that...")
