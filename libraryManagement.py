library={}
while True:
    print("\n1.Add Book")
    print("2.View Books")
    print("3.Issue Book")
    print("4.Return Book")
    print("5.Exit\n")
    try:
        choice=int(input("Enter your choice : "))
    except ValueError:
        print("Please enter a valid number!")
        continue
    if choice==1:
        try:
            book_id=int(input("Enter book ID : "))
        except ValueError:
            print("Please enter a valid number!")
            continue
        title=input("Enter title of the book : ")
        author=input("Enter author of the book : ")
        book={'Title':title,'Author':author,'Status':'Available'}
        library[book_id]=book
        print('Book added successfully!')
    elif choice==2:
        if not library:
            print("No books found.")
        else:
            print("Book_ID\tTitle\t\tAuthor\tStatus")
            print('-'*40)
            for book in library.keys():
                print(f"{book}\t{library[book]['Title']}\t{library[book]['Author']}\t{library[book]['Status']}")
    elif choice==3:
        title=input("Enter title of the book : ")
        isExists=False
        for book_id in library.keys():
                if title in library[book_id].values() and library[book_id]['Status']=='Available':
                    isExists=True
                    library[book_id]['Status']='Issued'
                    print("Book issued successfully!")
                    break  
        if not isExists:
            print("Book is not available.")      
    elif choice==4:
        title=input("Enter title of the book : ")
        isExists=False
        for book_id in library.keys():
            if title in library[book_id].values() and library[book_id]['Status']=='Issued':
                isExists=True
                library[book_id]['Status']='Available'
                print("Book returned successfully!")
                break
        if not isExists:
            print("Book is not available.") 
    elif choice==5:
        print("Thank you for using Library Management.")
        break
    else:
        print("Inavalid choice!\nPlease enter a valid choice.")
