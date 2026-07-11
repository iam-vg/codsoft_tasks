
def pw():
    import random
    import string
    
    pwlength=int(input("enter password length="))
    chars=string.ascii_letters+ string.digits+ string.punctuation
    randompw=""
    for i in range(pwlength):
        randompw += random.choice(chars)
    print("suggestive password is=",randompw)

if __name__=="__main__":
    pw()