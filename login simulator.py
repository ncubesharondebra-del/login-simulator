correct_username = "Gift Jr"
correct_password = "password123"

username = input("Enter username: ")
password = input("Enter password: ")


if username == correct_username and password == correct_password:
    print("Login successful! Welcome,", username)
else:
    print("Login failed. Incorrect username or password.")