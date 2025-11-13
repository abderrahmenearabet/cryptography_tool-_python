from modules.encryption import aes_ed, rsa_ed
from modules.hash import  hash_file,verify_integrity
from modules.password import verify_password, hash_pw,check_strength
from getpass import getpass 

def menu():
    print("\nSelect Operator")
    print("1. Hash file")
    print("2. Check file integrity")
    print("3. AES Encrypt/Decrypt")
    print("4. RSA Encrypt/Decrypt")
    print("5. Password Manager")
    print("0. Exit ")

print("""
Initiating Cryptography Toolkit v1.0...

\nWelcome, Agent! Your mission, should you choose to accept it:
- Analyze and hash files to detect tampering
- Encrypt and decrypt messages with AES and RSA
- Securely manage passwords and assess their strength

All systems online. Data protection protocols active.
Prepare to enter the world of digital secrecy!""")

while True:
    menu()
    choice = input("enter Choice(0~5): ")   
    if choice.startswith("0"):
        break
    elif choice.startswith("1"):
        file_path =input("Enter file path: ")
        print("\nSHA hash of file: ",hash_file(file_path))


    elif choice.startswith("2"):  
        file_path1 =input("Enter file path 1: ")
        file_path2 =input("Enter file path: 2 ")
        print(verify_integrity(file_path1, file_path2))
        

    elif choice.startswith("3"):
        message = input("Enter Message here: ")
        ciphertext,key,plaintext =aes_ed(message)
        print("AES key: ",key)
        print("AES plaintext: ",plaintext)
        print("AES ciphertext: ",ciphertext)
    elif choice.startswith("4"):
        message = input("Enter Message here: ")
        ciphertext,plaintext=rsa_ed(message)
        print("RSA message ,encrypted with a public key: ",ciphertext)
        print("RSA message ,decrypted with a secret key: ",plaintext
              )
    elif choice.startswith("5"):        
        while True:
            password1 =getpass("Enter password to check strength: ")
            print(check_strength(password1))
            if check_strength(password1).startswith("weak"):
                print("please choose stronger password")
            else:
                break
        hashed_password =hash_pw(password1)      
        print("Hashed password: ",hashed_password)  
        attempt= getpass(" Re-Enter password to verify: ")
        print(verify_password(attempt,hashed_password))
    else:
        print("Invalid choice")
print("you are exiting your cryptography tool stay safe out there!")            