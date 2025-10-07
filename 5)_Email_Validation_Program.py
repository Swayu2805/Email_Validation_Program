#Here I MAke A Program For the Email Verify or Not so here i toke some exception for the email varification so here i use some lots iof condtional statements
#and Here  you can write the correect format of email so we can verify the email address of the person 
email = input("Enter Your Email: ")
k = 0   # space flag
j = 0   # uppercase flag
d = 0   # invalid character flag

if len(email) >= 6:
    if email[0].isalpha():
        if "@" in email and email.count("@") == 1:
            if (email[-4] == ".") or (email[-3] == "."):
                for i in email:
                    if i.isspace():
                        k = 1
                    elif i.isalpha():
                        if i.isupper():
                            j = 1
                    elif i.isdigit():
                        continue
                    elif i =="_" or i== "." or i== "@":
                        continue
                    else:
                        d = 1
                if k == 1:
                    print("❌ Wrong Email: spaces are not allowed.")
                elif j == 1:
                    print("❌ Wrong Email: uppercase letters are not allowed.")
                elif d == 1:
                    print("❌ Wrong Email: invalid character used.")
                else:
                    print("✔ Valid Email Address!")
            else:
                print("❌ Wrong Email: domain must end with .com, .org, etc.")
        else:
            print("❌ Wrong Email: must contain exactly one '@'.")
    else:
        print("❌ Wrong Email: first character must be a letter.")
else:
    print("❌ Wrong Email: length must be at least 6 characters.")
