import sys
def initial_slambook():
    rows, cols=int(input("Enter initial number of contacts: ")),5
    slambook=[]
    print(slambook)
    for i in range(rows):
        print("Enter Person %d details in the following order: "% (i+1))
        print("NOTE = * INDICATES MANDATORY FIELDS")
        print(".............................................................")
        temp=[]
        for j in range(cols):
            if j==0:
                temp.append(str(input("Enter name: ")))
                if temp[j]=='' or temp[j]==' ':
                    sys.exit("Name is a mandatory field. Exiting the slambook...")
            if j==1:
                temp.append(int(input("Enter number: ")))
            if j==2:
                temp.append(str(input("Enter e-mail address: ")))
                if temp[j]=='' or temp[j]==' ':
                    temp[j]=None
            if j==3:
                temp.append(str(input("Enter date of birth (DD/MM/YYYY): ")))
                if temp[j]=='' or temp[j]==' ':
                    temp[j]=None
            if j==4:
                temp.append(str(input("Enter relationship (family/friends: ")))
                if temp[j]=='' or temp[j]==' ':
                    temp[j]=None
        slambook.append(temp)
    print(slambook)
    return slambook
def menu():
    print("********************************************************************")
    print("\t\t\t DIGITAL SLAM BOOK", flush=False)
    print("********************************************************************")
    print("\t You can perform these functions on this AMAZING digital slam book! :")
    print("1. Add a new contact")
    print("2. Remove a contact (if it exists)")
    print("3. Delete ALL your contacts")
    print("4. Search for your contacts")
    print("5. Display all of your contacts")
    print("6. Exit this slam book")
    choice=int(input("Please enter your choice: "))
    return choice
def add_contacts(pb):
    dip=[]
    for i in range(len(pb[0])):
        if i==0:
            dip.append(str(input("Enter name: ")))
        if i==1:
            dip.append(int(input("Enter number: ")))
        if i==2:
            dip.append(str(input("Enter e-mail address: ")))
        if i==3:
            dip.append(str(input("Enter date of birth: ")))
        if i==4:
            dip.append(str(input("Enter relationship (family/friends): ")))
    pb.append(dip)
    return pb
def remove_existing(pb):
    query=str(input("Enter the name of the contact that you wish to remove: "))
    temp=0
    for i in range(len(pb)):
        if query==pb[i][0]:
            temp+=1
            print(pb.pop(i))
            print("This query has been removed")
            return pb
        if temp==0:
            print("Sorry, you have entered an invalid query. \nPlease recheck and try again later.")
            return pb
def delete_all(pb):
    return pb.clear()
def search_existing(pb):
    choice=int(input("Enter search criteria:\n\n\n 1. Name\n 2. Number\n 3. E-mail ID\n 4.  D.O.B.\n 5. Relationship(family/friends)\n Please enter: "))
    temp=[]
    check=-1
    if choice==1:
        query=str(input("Please enter the name of the contact you wish to search: "))
        for i in range(len(pb)):
            if query==pb[i][0]:
                check=i
                temp.append(pb[i])
    elif choice==2:
        query=int(input("Please enter the number of the contact you wish to search: "))
        for i in range(len(pb)):
            if query==pb[i][0]:
                check=i
            temp.append(pb[i])
    elif choice==3:
        query=str(input("Enter the e-mail ID of the contact you wish to search: "))
        for i in range(len(pb)):
            if query==pb[i][0]:
                check=i
                temp.append(pb[i])
    elif choice==4:
        query=str(input("Enter D.O.B. of the contact you wish to search: "))
        for i in range(len(pb)):
            if query==pb[i][0]:
                check=i
                temp.append(pb[i])
    elif choice==5:
        query=str(input("Enter relationship with the Person you wish to search: "))
        for i in range(len(pb)):
            if query==pb[i][0]:
                check=i
                temp.append(pb[i])
    else:
        print("Invalid search criteria")
        return -1
    if check==-1:
        return -1
    else:
        display_all(temp)
        return check
def display_all(pb):
    if not pb:
        print("List is empty[]")
    else:
        for i in range(len(pb)):
            print(pb[i])
def thanks():
    print("********************************************************************")
    print("Thank you for using our directory")
    print("Please visit again")
    print("********************************************************************")
    sys.exit("Goodbye, have a NICE DAY!")
print("********************************************************************")
print("Hello, dear user. Welcome to our smartphone directory.")
print("You may now proceed to explore this directory...")
print("********************************************************************")
ch=1
pb = initial_slambook()
while ch in (1, 2, 3, 4, 5):
    ch=menu()
if ch==1:
    pb=add_contacts(pb)
elif ch==2:
    pb=remove_existing(pb)
elif ch==3:
    pb=delete_all(pb)
elif ch==4:
    d=search_existing(pb)
if d==-1:
    print("The contact does not exist. Please try again")
elif ch==5:
    display_all(pb)
else:
    thanks()