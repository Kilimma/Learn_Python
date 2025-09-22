users = {1: {"user_id": "1", "email": "kiekiem79@gmail.com", "name": "kiekie", "password": "kiekiem123", "is_admin": False},
         2:{"user_id": "2", "email": "osasere3@gmail.com", "name": "osasere", "password": "osasere123", "is_admin": False},
         3:{"user_id": "3", "email": "njanjoshuacharles@gmail.com", "name": "njan", "password": "njanjoshua123", "is_admin": False},}



def register(name= str, email= str, password= str):
    while True:  # keep asking until valid email is provided
        email = input("Enter your email: ").lower().strip()

        # Validating email format
        if "@" not in email or "." not in email:
            print({"Status": "error", "message": "Invalid email format. Please enter a valid email address."})
            continue # go back to start of the loop

        # Checking if user already exists
        for user_id, user in users.items():
            if email == user["email"]:
                print({"Status": "error", "message": "User email already exists. Please try again"})
                break  # ask again
        else:
            break  # exit loop if email is valid and not taken

    name = input("Enter your name: ").lower().strip()

    while True:  # loop for password validation
        password = input("Enter your password: ")

        # Validating password length
        if len(password) < 8:
            print({"Status": "error", "message": "Password must be at least 8 characters long."})
            continue

        # Checking if password contains both letters and numbers
        if not any(c.isdigit() for c in password) or not any(c.isalpha() for c in password):
            print({"Status": "error", "message": "Password must contain letters and numbers."})
            continue

        break  # valid password, exit loop
   

#Assign user ID
    user_id = len(users) + 1

#Save new users
    users[user_id] = {
    "user_id": user_id,
    "email": email,
    "name": name,
    "password": password,
    "is_admin": False
}

    print(f"User registered successfully. Welcome, {user_id}!")
     
register()

def login():

    while True:
        name = str(input("Enter your name: ")).lower()
        password = input("Enter your password: ")

        if name == "" or password == "":
            print("Fields cannot be empty")
            continue

        for user_id, user in users.items():
            if user["name"] == name and user["password"] == password:
                print(f"Login successful. Welcome back, {name}")  
                return
        print("Invalid credentials. Please try again")
login()

def remove_user():
    
        id = int(input("Enter your ID: "))
        
        if id == "":
            print("Fields cannot be empty")
         

        for user_id, user in users.items():
            if user_id == id:
                del users[user_id]
                print(f"User {user_id} removed successfully.")  
                return
           
        print("Invalid credentials. Please try again")
remove_user()

def list_users():
    for user_id, user in users.items():
        print(f"User_id: {user["user_id"]}, Name: {user["name"]}, Email: {user["email"]}.")
list_users()

def update_password():
    while True:
        name = str(input("Enter your name: ")).lower()
        old_password = input("Enter your old password: ")


        for user_id, user in users.items():
            if user["name"] == name and user["password"] == old_password:
                while True:
                    new_password = input("Enter your new password: ")

                    # Validating password length
                    if len(new_password) < 8:
                        print({"Status": "error", "message": "Password must be at least 8 characters long."})
                        continue

                    # Checking if password contains both letters and numbers
                    elif not any(c.isdigit() for c in new_password) or not any(c.isalpha() for c in new_password):
                        print({"Status": "error", "message": "Password must contain letters and numbers."})
                        continue

                    else:
                        user["password"] = new_password
                        print(f"Password updated successfully for user {name}.")
                        return
        print({"Status": "error", "message": f"Invalid credentials. Please try again"})        
        continue
update_password()