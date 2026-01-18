try:
    name = str(input("Your Name: "))
    age = int(input("Your Age  : "))
    print ("\nHello", name ,"You are", age, "years old")
    
except ValueError:
    print("\nPLEASE PUT YOUR RIGHT AGE")
