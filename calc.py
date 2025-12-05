print("viberi zalupu online")
print("1 plus")
print("2 minus")
print("3 umnozhenie ")
print("4 delenie")
choice = input("viberi zalupu (1-4): ")
a = float(input("Vvedi chislo A: "))
b = float(input("Vvedi chislo B: "))

if choice == "1":
    print("otvet:", a + b)

elif choice == "2":
    print("otvet:", a - b)

elif choice == "3":
    print("otvet:", a * b)

elif choice == "4":
    if b != 0:
        print("otvet:", a / b)
    else:
        print("tupoy debil na 0 ne delyat")
else:
    print("takogo netu loh")


