name  = str(input("NAME : "))
mark1 = int(input("MARK FOR SCIENCE: "))
mark2 = int(input("MARK FOR MATH: "))
mark3 = int(input("MARK FOR ENGLISH: "))

Total = mark1 + mark2 + mark3
avg   = Total/3

print(f"\nMARK for {name}")
print(f"Total mark is: {Total}")
print(f"Average marks is: {avg:.2f}")

