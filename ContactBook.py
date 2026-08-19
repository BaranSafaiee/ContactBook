class ContactBook:
    def __init__(self):
       self.contacts = {}
       try:
        with open ("contact.book.txt", "r") as f:
            for line in f:
                parts=line.split(",")
                self.contacts[parts[0]]=parts[1].strip()
       except FileNotFoundError:
          with open("contact.book.txt", "x"):
              pass
           
    
    def save(self):
        with open("contact.book.txt","w") as f:
            for name, number in self.contacts.items():
                contact=(name + "," +number + "\n")
                f.write(contact)

    def add_contact(self):
        name=input("enter your new contact's name: ")
        number=input("enter your contact's number: ")
        if number.isdigit()==False:
            print("Invalid phone number!")
        elif (name in self.contacts):
            print("This contact already exists.")
        else:
            self.contacts[name]=number
            print(self.contacts)
            self.save()

    def search_contact(self):
        search=input("searching... ")
        found=False
        for i in self.contacts.items():
                if search in i:
                    found=True
                    if search==i[0]:
                        print(i[1])
                    else:
                        print(i[0])
        if found==False:
            print("not existing")

    def edit_contact(self):
        EdName=input("enter the name you wanna change the number: ")
        if EdName in self.contacts:
            print(f"the number of {EdName} is {self.contacts[EdName]} right now.")
            EdNumber=input("enter the new number: ")
            if EdNumber.isdigit() == False:
                print("Invalid phone number!")
            else:
                self.contacts[EdName]=EdNumber
                print("changed")
                self.save()

        else:
            print("the contact doesn't exist.")

    def delete_contact(self):
        DelName=input("enter the name you wanna delite:")
        if DelName in self.contacts:
            del self.contacts[DelName]
            print("successfully delited!")
            self.save()

        else:
            print("doesn't exist.")
    
    def menu (self):
        while True:
            try:
                print("===== CONTACT BOOK ===== \n 1. Add contact \n 2. Search contact \n 3. Delete contact \n 4. Show all contacts \n 5. edit_contact \n 6. exist")
                option = int(input("\nChoose an option: "))
                if option==1:
                    self.add_contact()
                elif option==2:
                    self.search_contact()
                elif option==3:
                    self.delete_contact()
                elif option==4:
                    print("====== CONTACTS ====")
                    for name,number in self.contacts.items():
                        print(name+" : "+number+"\n")
                elif option==5:
                    self.edit_contact()
                elif option==6:
                    break
                else:
                    print("Invalid option!")
            except ValueError:
                print("Please enter a number.")




a = ContactBook()
a.menu()
