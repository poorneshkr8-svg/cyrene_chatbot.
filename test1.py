while True:
    a = (input("Hi Im cyrene, how are you today? "))
    if a.lower()=="good" or a.lower()=="great" or a.lower()=="fine":
        print("THat great to hear! I hope you have a wonderful day ahead.")
    else:
        print("I'm sorry to hear that. I hope things get better for you soon!")
        b = (input("Do you want to continue chatting? (yes/no) "))
        if b.lower()=="yes":
            break
        elif b.lower()=="no":
            print("Okay, have a great day!")
            exit()
        else:
            print("Please answer with 'yes' or 'no'.")