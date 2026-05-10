ulohy = []
while True:
    print("1. Pridaj ulohu")
    print("2. Ukaz ulohy")
    print("3. Ukoncit")
    choice = input("Vyber moznost: ")
    if choice == "1":
        uloha = input("Vloz ulohu: ")
        ulohy.append(uloha)
        print("Uloha pridana.")
    elif choice == "2":
        print("Tvoje ulohy:")
        for uloha in ulohy:
            print(uloha)
    elif choice == "3":
        print("Dovidenia!")
        break
    else:
        print("Nespravny vyber.")
