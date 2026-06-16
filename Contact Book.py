

contacts = []
def add_contact():
    print("\nADD NEW CONTACT")
    name = input("Enter Name    : ")
    phone = input("Enter Phone   : ")
    email = input("Enter Email   : ")
    address = input("Enter Address : ")

    contact = {
        "Name": name,
        "Phone": phone,
        "Email": email,
        "Address": address
    }

    contacts.append(contact)
    print("Contact Added Successfully!")
def view_contacts():
    print("\nCONTACT LIST")

    if not contacts:
        print("No Contacts Available!")
        return

    print("-" * 70)
    print("{:<20} {:<15}".format("NAME", "PHONE"))
    print("-" * 70)

    for contact in contacts:
        print("{:<20} {:<15}".format(contact["Name"], contact["Phone"]))
def search_contact():
    print("\nSEARCH CONTACT")
    search = input("Enter Name or Phone Number: ")

    found = False

    for contact in contacts:
        if search.lower() == contact["Name"].lower() or search == contact["Phone"]:
            print("\nContact Found")
            print("-" * 40)
            print("Name    :", contact["Name"])
            print("Phone   :", contact["Phone"])
            print("Email   :", contact["Email"])
            print("Address :", contact["Address"])
            found = True

    if not found:
        print("Contact Not Found!")
def update_contact():
    print("\nUPDATE CONTACT")
    phone = input("Enter Phone Number of Contact: ")

    for contact in contacts:
        if contact["Phone"] == phone:

            print("\nCurrent Details")
            print("Name    :", contact["Name"])
            print("Phone   :", contact["Phone"])
            print("Email   :", contact["Email"])
            print("Address :", contact["Address"])

            contact["Name"] = input("Enter New Name    : ")
            contact["Phone"] = input("Enter New Phone   : ")
            contact["Email"] = input("Enter New Email   : ")
            contact["Address"] = input("Enter New Address : ")

            print("Contact Updated Successfully!")
            return

    print("Contact Not Found!")
def delete_contact():
    print("\nDELETE CONTACT")
    phone = input("Enter Phone Number: ")

    for contact in contacts:
        if contact["Phone"] == phone:
            contacts.remove(contact)
            print("Contact Deleted Successfully!")
            return

    print("Contact Not Found!")

while True:

    print("\n")
    print("=" * 45)
    print("         CONTACT BOOK SYSTEM")
    print("=" * 45)
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")
    print("=" * 45)

    choice = input("Enter Your Choice (1-6): ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()

    elif choice == "3":
        search_contact()

    elif choice == "4":
        update_contact()

    elif choice == "5":
        delete_contact()

    elif choice == "6":
        print("\nThank You for Using Contact Book!")
        break

    else:
        print("Invalid Choice! Please Try Again.")