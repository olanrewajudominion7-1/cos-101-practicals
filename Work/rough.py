while True:
    name_1=input("Enter Name: ")
    count=0
    if name_1.strip() == "":
        print("INVALID INPUT")

    else:
        for beans in name_1:
            count+=1
        print(count)
