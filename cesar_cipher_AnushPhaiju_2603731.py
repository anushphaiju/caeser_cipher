'''This function shows function welcome which welcomes the user saying
    Welcome to Ceaser Cipher and further function'''
def welcome():
    print("Welcome to the Ceaser Cipher")
    print("\n This program encrypts and decrypts text using Ceaser Cipher")
def enter_message():
    '''
     This function shows user instruction about encrypte,decrypte or exit and to encrypte
     or decrypte from console or file so user can ecrypte or decrypte from file or console
     function call from file handling and encrypting or decrypting the file
    '''
    mode=input("You want to Encrypte(e) or Decrypte(d) or exit:")
    if mode == 'exit':
        print("Thanks for using the program:")
    elif mode == 'e':
        msg=input("Would you like read from file(f) or console(c):")
        if msg=='f':
            fname=input("Enter your file name:")
            file(fname,mode)
        elif msg=='c':
            encrypt()
        else:
            print("Please enter 'f' or 'c'")
    elif mode == 'd':
        msg=input("Would you like to read from file(f) or console(c):")
        if msg=='f':
            fname=input("Enter your file name:")
            file(fname,mode)
        elif msg=='c':
            decrypt()
        else:
            print("Please enter 'd' or 'e'")
def encrypt():
    '''
    This function shows encryption of a letter using shift as how many alphabets you
    want to shift using for loop using isalpha  checking if all characters are in string
    as showing output in capital letter using ascii value
    '''
    text=input("Enter a letter:").upper()
    shift=int(input("How many alphabets you want to shift:"))
    encrypted_text=""
    for letter in text:
        if letter.isalpha():
            letter = ord(letter)
            encrypted_letter = letter + shift
            if encrypted_letter > 90:
                encrypted_letter = encrypted_letter - 26
            encrypted_text+=chr(encrypted_letter)
        else:
            encrypted_text += letter
    print(encrypted_text)

def decrypt():
    text=input("Enter a letter:").upper()
    shift=int(input("How many alphabets you want to shift:"))
    decrypted_text=""
    for letter in text:
        if letter.isalpha():
            letter = ord(letter)
            decrypted_letter = letter - shift
            if decrypted_letter < 65:
                decrypted_letter = decrypted_letter + 26
            decrypted_text = decrypted_text + chr(decrypted_letter)
        else:
            decrypted_text += letter
    print(decrypted_text)
def file(fname,mode):
    try:
        with open(fname,"r") as file:
            content=file.read().upper()
        print(content)
        shift=int(input("How many alphabets you want to shift:"))
        if mode =='d':
            decrypted_text=""
            for letter in content:
                if letter.isalpha():
                    letter = ord(letter)
                    decrypted_letter = letter - shift
                    if decrypted_letter < 65:
                       decrypted_letter = decrypted_letter + 26
                    decrypted_text = decrypted_text + chr(decrypted_letter)
                else:
                    decrypted_text += letter
                print(decrypted_text)
        if mode =='e':
             encrypted_text=""
             for letter in content:
                  if letter.isalpha():
                     letter = ord(letter)
                     encrypted_letter = letter + shift
                     if encrypted_letter > 90:
                         encrypted_letter = encrypted_letter - 26
                     encrypted_text = encrypted_text + chr(encrypted_letter)
                  else:
                    encrypted_text += letter
                  print(encrypted_text)
    except FileNotFoundError:
        print("Error:File was not found")
def write_message():
    choice=input("Do you want to continue:").lower()
    if choice =='y':
        enter_message()
        write_message()
    elif choice =='n':
        print("Thank you for using the program")
    else:
        print("Please enter 'y' or 'n'")

welcome()
enter_message()
write_message()
