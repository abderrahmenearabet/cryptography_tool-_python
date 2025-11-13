from zxcvbn import zxcvbn
from getpass import getpass
import bcrypt

def check_strength(password):
    result = zxcvbn(password)
    score = result["score"]
    if score == 3:
        response ="strong enough password:score of 3"
    elif score == 4:
        response= "very strong password : score of 4"
    else:
        feedback   = result.get("feedback")    
        warning    = result.get("warning")
        suggestions= result.get("suggestions")
        response = "weak password : score of "+ str(score)
        response +="\nfeedback" + feedback
        response +="\nwarning" + warning
        for suggestion in suggestions:
            response += "\n"+ suggestion
    return response
def hash_pw(password):
    salt =bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode(),salt)
    return hashed

def verify_password(pw_attempt,hashed):
    if bcrypt.checkpw(pw_attempt.encode(),hashed):
        return "password is correct , access granted!"
    else:
        return "Incorrect password , access denied"



if __name__ == "__main__":

    while True:
        password1 = getpass("enter password to check strength: ")
        response = check_strength(password1)
        print(response)
        if response.startswith("weak"):
            print("please enter stronger password")
        else:
            break
    hashed_password =hash_pw(password1)
    print("hashed password :",hashed_password)
    attempt = getpass("Re-Enter to verify: ")
    print(verify_password(attempt,hashed_password))