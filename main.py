
pc = {
    "Apple II Plus" : {
        "Ram" : "16KB",
        "CPU" : "MOS 6502",
        "Company" : "Apple",
        "OS" : "Apple DOS",
        "Year" : 1980},
    "IBM PC 5150" : {
        "Ram" : "128KB",
        "CPU" : "Intel 8088",
        "Company" : "IBM",
        "OS" : "PC DOS",
        "Year" : 1981},
    "Commodore 64" : {
        "Ram" : "64KB",
        "CPU" : "MOS 6510",
        "Company" : "Commodore",
        "OS" : "BASIC",
        "Year" : 1982},
    "Apple Lisa" : {
        "Ram" : "1 MB",
        "CPU" : "68000",
        "Company" : "Apple",
        "OS" : "Lisa OS",
        "Year" : 1983},
    "Macintosh 128K" : {
        "Ram" : "128 KB",
        "CPU" : "68000",
        "Company" : "Apple",
        "OS" : "System 1",
        "Year" : 1984},
    "Atari 520ST" : {
        "Ram" : "512 KB",
        "CPU" : "68000",
        "Company" : "Atari",
        "OS" : "TOS",
        "Year" : 1985},
    "Macintosh II" : {
        "Ram" : "128 MB",
        "CPU" : "68020",
        "Company" : "Apple",
        "OS" : "System 6",
        "Year" : 1987},
    "Atari Portfolio" : {
        "Ram" : "128 KB",
        "CPU" : "80C88",
        "Company" : "Atari",
        "OS" : "DIP DOS",
        "Year" : 1989}
}
def menu():
    print("\n====================\nRetro Computer Archive - v0.0.1\nSince : 1981\n====================")
    print("1.Show Computers")
    print("2.Search Computer")
    print("3.Add a New Computer")
    print("4.Edit Computer")
    print("5.Delete Computer")
    print("6.Save Computer Info")
    print("7.Save Your Computer Info")
    print("8.Exit")
def editmenu():
    print("\n1.Edit RAM")
    print("2.Edit CPU")
    print("3.Edit Company")
    print("4.Edit OS")
    print("5.Edit Year")
    print("6.Edit Name of Computer")
    g = int(input("Press a Key(1/6)... "))
    if g == 1:
        v = input("Enter the new value: ")
        pc[i3]["Ram"] = v
        print("Edited Successfully!")
    elif g == 2:
        v1 = input("Enter the new value: ")
        pc[i3]["CPU"] = v1
        print("Edited Successfully!")
    elif g == 3:
        v3 = input("Enter the new value: ")
        pc[i3]["Company"] = v3
        print("Edited Successfully!")
    elif g == 4:
        v4 = input("Enter the new value: ")
        pc[i3]["OS"] = v4
        print("Edited Successfully!")
    elif g == 5:
        v5 = input("Enter the new value: ")
        pc[i3]["Year"] = v5
        print("Edited Successfully!")
    elif g == 6:
        v6 = input("Enter the new value: ")
        if i3 in pc:
            pc[v6] = pc.pop(i3)
            print("Edited Successfully!")
        else:
            print("Unavailable Try Again!")
def addmenu():
    pcname = input("Enter The Name of Computer: ")
    pcram = input("Enter Ram: ")
    pcpu = input("Enter CPU: ")
    pccom = input("Enter Company: ")
    pcos = input("Enter OS: ")
    pcy = input("Enter Year(Release Date): ")
    filename = input("Enter The Name of File: ")
    with open(f"{filename}.txt", "w") as file2:
        file2.write("-----------------\n")
        file2.write(f"Name : {pcname}\n")
        file2.write(f"RAM : {pcram}\n")
        file2.write(f"CPU : {pcpu}\n")
        file2.write(f"Company : {pccom}\n")
        file2.write(f"OS : {pcos}\n")
        file2.write(f"Year : {pcy}\n")
        file2.write("-----------------")
    print("Saved Successfully!")

while True:
    menu()
    ans = int(input("Press a Key(1/8)... "))
    if ans == 1:
        for i in pc:
            print(f"{i}")
    elif ans == 2:
        i1 = input("Enter The Name of Computer: ")
        if i1 in pc:
            print(pc[i1])
        else:
            print("Unavailable! Try Again")
    elif ans == 3:
        i2 = input("Enter The Name: ")
        ramc = input("Enter The Ram: ")
        cpuc = input("Enter The Cpu: ")
        comp = input("Enter The Company: ")
        os = input("Enter The OS: ")
        year = input("Enter The Year: ")
        pc[i2] = {
            "Ram" : f"{ramc}",
            "CPU" : f"{cpuc}",
            "Company" : f"{comp}",
            "OS" : f"{os}",
            "Year" : f"{year}"
        }
        print("Added Successfully!")
    elif ans == 4:
        i3 = input("Enter Name of Computer: ")
        editmenu()
    elif ans == 5:
        i4 = input("Enter The Name of Computer: ")
        if i4 in pc:    
            pc.pop(i4)
            print("Deleted Successfully!")
        else:
            print("Unavailable! Try Again")
    elif ans == 6:
        i5 = input("Enter The Name of Computer: ")
        if i5 in pc:
            n = pc[i5]
            with open(f"{i5}.txt", "w") as file:
                file.write(f"{n}")
            print("Saved Successfully!")
        else:
            print("Unavailable! Try Again")
    elif ans == 7:
        addmenu()
    elif ans == 8:
        break
    else:
        print("Invalid Charecter!")
