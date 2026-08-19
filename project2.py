import random

user_db = {}


def check_password_strength(password):
    if len(password) < 6:
        return False, "Password must be at least 6 characters."

    if not any(char.isupper() for char in password):
        return False, "Password must contain an uppercase letter."

    if not any(char.isdigit() for char in password):
        return False, "Password must contain a digit."

    return True, "Password is strong."


def register_user():
    print("\n========== USER REGISTRATION ==========")

    username = input("Create Username: ").strip()

    if not username:
        print("Username cannot be empty!")
        return

    if username in user_db:
        print("Username already exists!")
        return

    password = input("Create Password: ").strip()

    valid, message = check_password_strength(password)

    if not valid:
        print("Registration Failed:", message)
        return

    pin = input("Create 4-Digit PIN: ").strip()

    if len(pin) != 4 or not pin.isdigit():
        print("PIN must contain exactly 4 digits.")
        return

    question = input("Create Security Question: ").strip()

    if not question:
        print("Security question cannot be empty!")
        return

    answer = input("Enter Security Answer: ").strip().lower()

    if not answer:
        print("Security answer cannot be empty!")
        return

    user_db[username] = {
        "password": password,
        "pin": pin,
        "question": question,
        "answer": answer
    }

    print("\nRegistration Successful!")
    print("You can now login.\n")


def level_1_password(username):
    print("\n========== LEVEL 1 ==========")

    password = input("Enter Password: ")

    if password == user_db[username]["password"]:
        print("Level 1 Passed!")
        return True

    print("Wrong Password!")
    return False


def level_2_otp():
    print("\n========== LEVEL 2 ==========")

    otp = str(random.randint(1000, 9999))

    print("Your OTP is:", otp)

    entered_otp = input("Enter OTP: ").strip()

    if entered_otp == otp:
        print("Level 2 Passed!")
        return True

    print("Wrong OTP!")
    return False


def level_3_security(username):
    print("\n========== LEVEL 3 ==========")

    pin = input("Enter Security PIN: ").strip()

    if pin != user_db[username]["pin"]:
        print("Wrong PIN!")
        return False

    print("\nSecurity Question:")
    print(user_db[username]["question"])

    answer = input("Enter Answer: ").strip().lower()

    if answer == user_db[username]["answer"]:
        print("Level 3 Passed!")
        return True

    print("Wrong Security Answer!")
    return False


def login_user():
    print("\n========== USER LOGIN ==========")

    username = input("Enter Username: ").strip()

    if username not in user_db:
        print("User does not exist!")
        print("Please register first.")
        return

    if not level_1_password(username):
        print("\nACCESS DENIED at Level 1")
        return

    if not level_2_otp():
        print("\nACCESS DENIED at Level 2")
        return

    if not level_3_security(username):
        print("\nACCESS DENIED at Level 3")
        return

    print("\n======================================")
    print("          ACCESS GRANTED")
    print(f"          Welcome, {username}!")
    print("======================================\n")


def main():
    while True:
        print("======================================")
        print("       THREE LEVEL SECURITY SYSTEM")
        print("======================================")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        print("======================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            register_user()

        elif choice == "2":
            login_user()

        elif choice == "3":
            print("\nThank you for using the system!")
            break

        else:
            print("Invalid choice! Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()