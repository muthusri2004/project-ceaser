def encrypt(text, shift):
    result = ""
    shift = shift % 26

    for char in text:
        if char.isalpha():
            base = 65 if char.isupper() else 97
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char

    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


while True:
    print("\n==== Caesar Cipher Program ====")

    message = input("Enter your message: ")

    try:
        shift = int(input("Enter shift value: "))
    except ValueError:
        print("Invalid shift value!")
        continue

    print("1. Encrypt")
    print("2. Decrypt")
    print("3. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        print("Encrypted:", encrypt(message, shift))

    elif choice == "2":
        print("Decrypted:", decrypt(message, shift))

    elif choice == "3":
        print("Exiting...")
        break

    else:
        print("Invalid choice")
