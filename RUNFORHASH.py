from werkzeug.security import generate_password_hash

"""
this is just to create hashed passwords for new staff accounts in the database. not actually used in the website
"""

password = input("Enter the password: ")

print(generate_password_hash(password))