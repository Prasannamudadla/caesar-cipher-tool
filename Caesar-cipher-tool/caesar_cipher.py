# Caesar Cipher Tool

def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():  # Only encrypt letters
            shift_base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)

def brute_force_decrypt(text):
    print("\nTrying all possible shifts:\n")
    for s in range(1, 26):
        print(f"Shift {s:2}: {decrypt(text, s)}")  # nicely formatted shift number
    print("\nDone.")

def main():
    print("=== Caesar Cipher Tool ===")
    
    while True:
        choice = input("\nEnter 'e' to encrypt, 'd' to decrypt, 'b' for brute-force, 'q' to quit: ").lower()
        
        if choice == 'q':
            print("Exiting Caesar Cipher Tool. Goodbye!")
            break
        
        text = input("Enter the message: ")

        if choice in ['e', 'd']:
            while True:
                try:
                    shift = int(input("Enter shift key (0-25): "))
                    if 0 <= shift <= 25:
                        break
                    else:
                        print("Shift must be between 0 and 25.")
                except ValueError:
                    print("Please enter a valid integer for shift key.")

            if choice == 'e':
                print("Encrypted message:", encrypt(text, shift))
            else:
                print("Decrypted message:", decrypt(text, shift))
        
        elif choice == 'b':
            brute_force_decrypt(text)
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
