def encrypt(text, shift):
    alphabet = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", 
                "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", 
                "U", "V", "W", "X", "Y", "Z"]
    
    new_text = []

    for char in text:
        if char in alphabet:
            char_index = alphabet.index(char)
            new_index = (char_index + shift) % 26
            new_text.append(alphabet[new_index])
        else:
            new_text.append(char)

    print("Result:", "".join(new_text))

def decrypt(decrypt_text,shift):
    pass


print("Text to encrypt:")
text = input().upper()
print("Shift:")
shift = int(input())

encrypt(text, shift)