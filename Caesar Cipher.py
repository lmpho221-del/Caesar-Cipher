def encript(message, key):
    result = ""
    for character in message:
        if ord(character) <= 126 and ord(character) >= 32:
            result += chr((ord(character) - 32 + key) % 95 + 32)
        else:
            result += character
    return result


def decript(message, key):
    result = ""
    for character in message:
        if ord(character) <= 126 and ord(character) >= 32:
            result += chr((ord(character) - 32 - key) % 95 + 32)
        else:
            result += character
    return result


user_choice = input("Enter e to encript or d decript ")
while user_choice!= "e" and user_choice!= "d":
        user_choice = input("Enter e to encript or d decript ")
if user_choice == "e":
    message = input("Enter message ")
    while message == "":
        message = input("Please enter message ")
    key = input("Enter key ")
    while not key.isdigit():
        key = input("Your key must be a number!")
    key = int(key)
    print(encript(message, key))

elif user_choice == "d":
    message = input("Enter message ")
    while message == "":
            message = input("Please enter message ")
    key = input("Enter key ")
    while not key.isdigit():
        key = input("Your key must be a number!")
    key = int(key)
    print(decript(message, key))

