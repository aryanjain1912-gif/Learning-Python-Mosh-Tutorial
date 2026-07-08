command = ""
started = False
while True:
   command = input("> ").lower()
   if "help" == command:
        print("""
Start - To start the car 
stop - to stop the car
quit - to quit  """)
   elif command == "start":
        if started:
            print("Hey what r u doing car is already started")
        else:
            started = True
            print("Car has been started")
   elif command == "stop":
        if not started  :
            print("Hey what r u doing car is already stopped")
        else:
            started = False
            print("Car has been stopped")
   elif command == "quit":
        break
   else:
        print("Can't Understand")






