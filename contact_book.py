contacts={}
def add_contact():
    data=input("Enter name and number separated by space : ").split()
    contacts[data[0]]=data[1]
    print("Contact added successfully!")
    print('\n--------------------------\n')
def delete_contact():
    name=input("Enter name  : ")
    if name in contacts.keys():
        del contacts[name]
        print("Contact deleted successfully!")
    else:
        print("Contact not exists!")
    print('\n--------------------------\n')
def search_contact():
    name=input("Enter name : ")
    if name in contacts.keys():
        print(name+' : '+contacts[name])
        print("Contact retrived successfully!")
    else:
        print("Contact not exists!")
    print('\n--------------------------\n')
def update_contact():
    name=input("Enter name : ")
    if name in contacts.keys():
        num=input("Enter new number : ")
        contacts[name]=num
        print("Contact updated successfully!")
    else:
        print("Contact not exists!")
    print('\n--------------------------\n')
def view_contacts():
    for name,num in contacts.items():
        print(name+' : '+num)
    print('\n--------------------------\n')
choice=0
while choice != 6:
    print('\n--------------------------\n')
    print("1.Add contact")
    print("2.Search contact")
    print("3.Delete contact")
    print("4.Update contact")
    print("5.View contacts")
    print("6.Exit")
    print('\n--------------------------\n')
    choice=int(input("Enter your choice : "))
    print('\n--------------------------\n')
    if choice==1:
        add_contact()
    elif choice==2:
        search_contact()
    elif choice==3:
        delete_contact()
    elif choice==4:
        update_contact()
    elif choice==5:
        view_contacts()