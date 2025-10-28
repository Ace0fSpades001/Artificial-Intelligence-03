def login(username, password):
   
    correct_user = "umairahmed0429@gmail.com"
    correct_pass = "Umair@0429"
    if username == correct_user and password == correct_pass:
        return True
    else:
        return False


print("Simple Login System")
u = input("Enter username: ")
p = input("Enter password: ")
if login(u, p):
    print("Login successful. Welcome,", u)
else:
    print("Invalid username or password.")
