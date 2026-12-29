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

if user_choice == "e" or user_choice == "E":
    message = input("Enter message ")
    key = int(input("Enter key "))
    print(encript(message, key))

elif user_choice == "d" or user_choice == "D":
    message = input("Enter message ")
    key = int(input("Enter key "))
    print(decript(message, key))