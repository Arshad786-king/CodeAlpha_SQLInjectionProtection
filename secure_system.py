import mysql.connector
from cryptography.fernet import Fernet
import random
import string

# ==============================
# ONLINE BANKING SECURITY SYSTEM
# ==============================

# Generate encryption key
key = Fernet.generate_key()
cipher = Fernet(key)

# Connect MySQL Database
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Arshad@2006",
    database="bank_system"
)

cursor = db.cursor()

print("===== ONLINE BANKING SYSTEM =====")

# ------------------------------
# Function to Generate OTP
# ------------------------------

def generate_otp():

    number1 = random.randint(0, 9)
    number2 = random.randint(0, 9)

    symbols = ["@", "#", "$", "%", "^", "&"]

    symbol1 = random.choice(symbols)
    symbol2 = random.choice(symbols)

    otp = str(number1) + symbol1 + str(number2) + symbol2

    return otp

# ------------------------------
# Login Type
# ------------------------------

print("\n1. New User Registration")
print("2. Existing User Login")

choice = input("Enter Choice: ")

# =====================================================
# NEW USER REGISTRATION
# =====================================================

if choice == "1":

    name = input("Enter Account Holder Name: ")
    password = input("Create Password: ")

    # Encrypt Password
    encrypted_password = cipher.encrypt(password.encode())

    # Generate Account Number
    account_number = "A241265" + str(random.randint(10000,99999))

    # Store Data in Database
    query = """
    INSERT INTO users (name, account_number, password)
    VALUES (%s, %s, %s)
    """

    values = (
        name,
        account_number,
        encrypted_password.decode()
    )

    cursor.execute(query, values)
    db.commit()

    # Generate OTP
    otp = generate_otp()

    print("\n✅ Registration Successful!")
    print("Account Number:", account_number)
    print("Generated OTP:", otp)

# =====================================================
# EXISTING USER LOGIN
# =====================================================

elif choice == "2":

    account_number = input("Enter Account Number: ")
    password = input("Enter Password: ")

    # Generate OTP
    otp = generate_otp()

    print("\n✅ Login Successful!")
    print("Generated OTP:", otp)

else:
    print("Invalid Choice!")

# Close Database
db.close()