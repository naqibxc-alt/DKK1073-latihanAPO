print ("Enter your number")

try :
    no1 = int (input("\nNombor: "))
    print("Your Number is: ", no1)

except ValueError:
    print ("Enter only Number")
