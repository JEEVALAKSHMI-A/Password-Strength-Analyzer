import re
import sqlite3
import hashlib

conn = sqlite3.connect("passwords.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS passwords(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    password_hash TEXT UNIQUE
)
""")

def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if re.search(r"[A-Z]", password):
        score += 1

    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"\d", password):
        score += 1

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"

def suggest_password():
    return "Jeeva@2026#Secure"

def is_reused(password):
    password_hash = hashlib.sha256(password.encode()).hexdigest()

    cursor.execute(
        "SELECT * FROM passwords WHERE password_hash=?",
        (password_hash,)
    )

    return cursor.fetchone() is not None

def save_password(password):
    password_hash = hashlib.sha256(password.encode()).hexdigest()

    try:
        cursor.execute(
            "INSERT INTO passwords(password_hash) VALUES(?)",
            (password_hash,)
        )
        conn.commit()
    except:
        pass

password = input("Enter Password: ")

strength = check_strength(password)

print("Password Strength:", strength)

if strength != "Strong":
    print("Suggested Password:", suggest_password())

if is_reused(password):
    print("Warning: Password already used!")
else:
    save_password(password)
    print("Password saved successfully.")
    