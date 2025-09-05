# Ask User for sign up or login including an exit
prompt = input("Sign up Or Log in (Enter 'Exit' to quit): ")
# Sign up
if prompt == "Sign up":
    print("Sign Up")
    name = input("Enter your name: ")
    password = input("Create your password: ")
    print("Account Created Successfully!")
# Log in
    print("Log In")
    username = input("Enter username: ")
    pass_word = input("Enter password: ")
    if name == username and password == pass_word:
        print("Log In Successfuly!")
    elif name != username and password == pass_word:
        print("Invalid Username!")
    elif name == username and password != pass_word:
        print("Incorrect password!")
    else:
        print("Invalid Credentials!")
elif prompt == "Log in":
    print("Log in")
    name = input()
    password = input()
    username = input("Enter username: ")
    pass_word = input("Enter password: ")
    if name == username and password == pass_word:
        print("Log In Successfuly!")
    elif name != username and password == pass_word:
        print("Invalid Username!")
    elif name == username and password != pass_word:
        print("Incorrect password!")
    else:
        print("Invalid Credentials!")
# Exit
elif prompt == "Exit":
    print("Exiting...")

else:
    print("Kindly Enter: Sign in / Log in / Exit")
