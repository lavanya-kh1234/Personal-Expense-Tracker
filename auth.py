
import hashlib
import secrets
import hmac
from getpass import getpass
from storage import USER_FILE, load_json, save_json, initialize_files


def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        600000
    ).hex()


def create_account(username, password, role="user"):
    users = load_json(USER_FILE)

    if username in users:
        return False

    salt = secrets.token_hex(16)

    users[username] = {
        "password": hash_password(password, salt),
        "salt": salt,
        "role": role
    }

    save_json(USER_FILE, users)
    return True


def setup_admin():
    users = load_json(USER_FILE)

    if "admin" not in users:
        password = getpass("Create admin password: ")
        create_account("admin", password, "admin")


def register_user():
    username = input("Create username: ").strip().lower()
    password = getpass("Create password: ")

    if not username or len(password) < 8:
        print("Enter a username and at least 8 password characters.")
        return

    if create_account(username, password):
        print("Registration successful!")
    else:
        print("Username already exists!")


def login(required_role="user"):
    users = load_json(USER_FILE)

    username = input("Username: ").strip().lower()
    password = getpass("Password: ")

    if username in users:
        account = users[username]

        entered_hash = hash_password(
            password, account["salt"]
        )

        if (hmac.compare_digest(entered_hash, account["password"])
                and account["role"] == required_role):
            print(f"Login successful! Welcome, {username}")
            return username

    print("Invalid username, password or role!")
    return None


if __name__ == "__main__":
    initialize_files()
    setup_admin()

    while True:
        print("\n===== LOGIN SYSTEM =====")
        print("1. Register User")
        print("2. User Login")
        print("3. Admin Login")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            register_user()

        elif choice == "2":
            login("user")

        elif choice == "3":
            login("admin")

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")
