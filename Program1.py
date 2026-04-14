user_name = input("Enter your name: ")

if len(user_name) >= 3:
    msg = "Hello <<UserName>>, How are you?"
    msg = msg.replace("<<UserName>>", user_name)
    print(msg)
else:
    print("Name is too short")