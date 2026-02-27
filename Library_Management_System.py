import json
import datetime
import bcrypt

# Global Variables
super_admin = {"username": "Suhail", "password": bcrypt.hashpw("admin123".encode('utf-8'), bcrypt.gensalt())}  # Store hashed password
library_data = "library_data.json"


def read_json():
    try:
        with open(library_data, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print("Library file not found. Creating a new one.")
        return {"members": {}, "librarians": {}, "books": {}}
    except json.JSONDecodeError:
        print("Error reading the library data. Creating an empty library.")
        return {"members": {}, "librarians": {}, "books": {}}


def write_json(data):
    with open(library_data, "w") as f:
        json.dump(data, f, indent=4)


# Super Admin Login
def login():
    global super_admin
    if super_admin is None:
        username = input("Create a Super Admin username: ")
        password = input("Create a Super Admin password: ")
        super_admin = {"username": username, "password": bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())}
        print("Super Admin account created successfully!\n")
    else:
        username = input("Enter Super Admin username: ")
        password = input("Enter Super Admin password: ")
        if username == super_admin["username"] and bcrypt.checkpw(password.encode('utf-8'), super_admin["password"]):
            print("Login successful!\n")
        else:
            print("Invalid credentials, try again.\n")
            login()


def logout():
    print("Logged out successfully!")


# Member Information Management
def add_member():
    library_data = read_json()
    members = library_data["members"]  # Access the "members" section of the library data
    # Get new member details from the user
    member_id = input("Enter member ID: ")
    member_name = input("Enter member name: ")
    member_password = input("Enter member password: ").encode('utf-8')
    hashed_password = bcrypt.hashpw(member_password, bcrypt.gensalt())  # Hash the password
    if member_id not in members:   # If it doesn't exist, add the new member to the members dictionary
        members[member_id] = {
            "name": member_name,
            "password": hashed_password.decode('utf-8')  # Store hashed password as a string
        }
        write_json(library_data)
        print(f"Member {member_name} added successfully!\n")
    else:
        print("Member ID already exists.\n")


def view_members():
    library_data = read_json()
    members = library_data["members"]  # Access the "members" section of the library data
    print("Members Information:")
    if members:   # Check if there are any members in the library data
        for member_id, member_info in members.items():
            print(f"ID: {member_id}, Name: {member_info['name']}")
    else:
        print("No members found.")
    print()   # Blank line for formatting


def search_member():
    library_data = read_json()
    members = library_data["members"]  # Access the "members" section of the library data
    member_id = input("Enter member ID to search: ")
    if member_id in members:
        print(f"Member found: ID: {member_id}, Name: {members[member_id]}")
    else:
        print("Member not found.")
    print()


def edit_member():
    library_data = read_json()
    members = library_data["members"]  # Access the "members" section of the library data
    member_id = input("Enter member ID to edit: ")
    if member_id in members:
        new_name = input(f"Enter new name for member {members[member_id]['name']} (or press Enter to skip): ")
        new_password = input(f"Enter new password (or press Enter to keep current): ")

        # Update the name if a new one was provided
        if new_name:
            members[member_id]['name'] = new_name
        if new_password:
            hashed_password = bcrypt.hashpw(new_password.encode('utf-8'), bcrypt.gensalt())
            members[member_id]['password'] = hashed_password.decode('utf-8')

        write_json(library_data)
        print("Member information updated successfully!\n")
    else:
        print("Member not found.\n")


def remove_member():
    library_data = read_json()
    members = library_data["members"]  # Access the "members" section of the library data
    member_id = input("Enter member ID to remove: ")
    if member_id in members:
        removed_member = members.pop(member_id)   # Remove the member from the dictionary and store removed information
        write_json(library_data)
        print(f"Member {removed_member} removed successfully!\n")
    else:
        print("Member not found.\n")


# Librarian Information Management
def add_librarian():
    library_data = read_json()
    librarians = library_data["librarians"]  # Access the "librarians" section of the library data
    # librarian details
    librarian_id = input("Enter librarian ID: ")
    librarian_name = input("Enter librarian name: ")
    librarian_password = input("Enter librarian password: ").encode('utf-8')  # Encode password for hashing
    hashed_password = bcrypt.hashpw(librarian_password, bcrypt.gensalt())  # Hash the password

    if librarian_id not in librarians:  # Check if the librarian ID already exists
        librarians[librarian_id] = {  # Add new librarian details
            'name': librarian_name,
            'password': hashed_password.decode('utf-8')  # Store hashed password as a string
        }
        write_json(library_data)
        print(f"Librarian {librarian_name} added successfully!\n")
    else:
        print("Librarian ID already exists.\n")


def view_librarians():
    library_data = read_json()
    librarians = library_data["librarians"]  # Access the "librarians" section of the library data
    print("Librarians Information:")
    if librarians:
        for librarian_id, info in librarians.items():
            print(f"ID: {librarian_id}, Name: {info['name']}")
    else:
        print("No librarians found.")
    print()


def search_librarian():
    library_data = read_json()
    librarians = library_data["librarians"]  # Access the "librarians" section of the library data
    librarian_id = input("Enter librarian ID to search: ")
    if librarian_id in librarians:
        print(f"Librarian found: ID: {librarian_id}, Name: {librarians[librarian_id]}")
    else:
        print("Librarian not found.")
    print()


def edit_librarian():
    library_data = read_json()
    librarians = library_data["librarians"]  # Access the "librarians" section of the library data
    librarian_id = input("Enter librarian ID to edit: ")
    if librarian_id in librarians:
        new_name = input(f"Enter new name for librarian {librarians[librarian_id]['name']} (or press Enter to skip): ")
        new_password = input(f"Enter new password (or press Enter to keep current): ")

        if new_name:  # If a new name is provided
            librarians[librarian_id]['name'] = new_name  # Update the name
        if new_password:  # If a new password is provided
            hashed_password = bcrypt.hashpw(new_password.encode('utf-8'), bcrypt.gensalt())
            librarians[librarian_id]['password'] = hashed_password.decode('utf-8')  # Store hashed password as a string
        write_json(library_data)
        print("Librarian information updated successfully!\n")
    else:
        print("Librarian not found.\n")


def remove_librarian():
    library_data = read_json()
    librarians = library_data["librarians"]  # Access the "librarians" section of the library data
    librarian_id = input("Enter librarian ID to remove: ")
    if librarian_id in librarians:
        removed_librarian = librarians.pop(librarian_id)  # Remove the librarian and get their details
        write_json(library_data)
        print(f"Librarian {removed_librarian} removed successfully!\n")
    else:
        print("Librarian not found.\n")


# Book Catalogue Management
def add_book():
    library_data = read_json()
    books = library_data["books"]  # Access the "books" section of the library data
    # Book Details
    book_id = input("Enter book ID: ")
    book_title = input("Enter book title: ")
    author = input("Enter author name: ")
    year = input("Enter year of publication: ")
    if book_id not in books:  # Check if the book ID already exists
        books[book_id] = {"title": book_title, "author": author, "year": year, "available": True}   # Add new book details to the library data
        write_json(library_data)
        print(f"Book '{book_title}' added successfully!\n")
    else:
        print("Book ID already exists.\n")


def view_books():
    library_data = read_json()
    books = library_data["books"]  # Access the "books" section of the library data
    print("Book Catalogue:")
    if books:
        for book_id, info in books.items():
            print(f"ID: {book_id}, Title: {info['title']}, Author: {info['author']}, Year: {info['year']}, Available: {'Yes' if info['available'] else 'No'}")
    else:
        print("No books found.")
    print()


def search_book():
    library_data = read_json()
    books = library_data["books"]  # Access the "books" section of the library data
    book_id = input("Enter book ID to search: ")
    if book_id in books:
        info = books[book_id]  # Retrieve book information
        print(f"Book found: ID: {book_id}, Title: {info['title']}, Author: {info['author']}, Year: {info['year']}")
    else:
        print("Book not found.")
    print()


def edit_book():
    library_data = read_json()
    books = library_data["books"]  # Access the "books" section of the library data
    book_id = input("Enter book ID to edit: ")
    if book_id in books:
        new_title = input(f"Enter new title for book '{books[book_id]['title']}': ")
        new_author = input(f"Enter new author (current: {books[book_id]['author']}): ")
        new_year = input(f"Enter new publication year (current: {books[book_id]['year']}): ")
        books[book_id].update({"title": new_title, "author": new_author, "year": new_year})
        write_json(library_data)
        print("Book information updated successfully!\n")
    else:
        print("Book not found.\n")


def remove_book():
    library_data = read_json()
    books = library_data["books"]  # Access the "books" section of the library data
    book_id = input("Enter book ID to remove: ")
    if book_id in books:
        removed_book = books.pop(book_id)   # Remove the book and get its details
        write_json(library_data)
        print(f"Book '{removed_book['title']}' removed successfully!\n")
    else:
        print("Book not found.\n")


# Loan Management
def check_loan_eligibility(member_id):
    library_data = read_json()
    loaned_books = library_data.get("loaned_books", {}).get(member_id, [])  # Get the list of loaned books for the member

    # Check if the user has already borrowed 5 books
    if len(loaned_books) >= 5:
        print("Loan limit reached. You cannot borrow more than 5 books.")
        return False

    total_overdue_fees = sum(book.get("overdue_fees", 0) for book in loaned_books)

    # Check for overdue books
    for book in loaned_books:
        overdue_fees = book.get("overdue_fees", 0)
        if overdue_fees != 0:
            print(f"You have overdue books with fees RM{total_overdue_fees}. Please settle your fees before borrowing new books.")
            return False

    return True


def perform_loan():
    library_data = read_json()
    members = library_data["members"]  # Access the "members" section
    books = library_data["books"]  # Access the "books" section of the library data
    global member_id  # Declare member_id as a global variable
    member_id = input("Enter member ID for loan: ")
    book_id = input("Enter book ID for loan: ")

    if member_id in members and book_id in books:
        # Check loan eligibility
        if not check_loan_eligibility(member_id):
            return  # Exit if the member is not eligible for a new loan

        if books[book_id]["available"]:
            books[book_id]["available"] = False
            loan_date = datetime.datetime.now().date()
            return_date = loan_date + datetime.timedelta(days=14)  # 2-week loan

            # Add to loaned_books record
            if "loaned_books" not in library_data:
                library_data["loaned_books"] = {}

            # Initialize member entry in loaned_books if not present
            if member_id not in library_data["loaned_books"]:
                library_data["loaned_books"][member_id] = []

            # Add the loan details to the record
            library_data["loaned_books"][member_id].append({
                "title": books[book_id]["title"],
                "loan_date": str(loan_date),
                "due_date": str(return_date),
                "overdue_fees": 0
            })

            write_json(library_data)
            print(
                f"Loan successful! Book '{books[book_id]['title']}' loaned to {members[member_id]['name']} until {return_date}.")
        else:
            print("Sorry, the book is currently not available.\n")
    else:
        print("Invalid member ID or book ID.\n")


def return_book():
    library_data = read_json()
    members = library_data["members"]  # Access the "members" section
    books = library_data["books"]  # Access the "books" section of the library data
    member_id = input("Enter member ID returning the book: ")
    book_id = input("Enter book ID returning: ")

    # In return_book function
    if member_id in members and book_id in books:
        if not books[book_id]["available"]:  # Check if the book is currently loaned out
            books[book_id]["available"] = True  # Check if the book is currently loaned out
            print(f"Book '{books[book_id]['title']}' returned successfully by {members[member_id]}.\n")
            write_json(library_data)
        else:
            print("This book was not loaned out.\n")
    else:
        print("Invalid member ID or book ID.\n")

    # Remove the book from the loaned_books record
    if member_id in library_data["loaned_books"]:
        loaned_books = library_data["loaned_books"][member_id]  # Get the list of loaned books for the member
        loaned_books = [book for book in loaned_books if book["title"] != books[book_id]["title"]]  # Filter out the returned book
        library_data["loaned_books"][member_id] = loaned_books  # Update the loaned_books record
        write_json(library_data)


# Librarian Login
def librarian_login():
    library_data = read_json()
    librarians = library_data.get("librarians", {})  # Access the "librarians" section of the data
    while True:  # Loop indefinitely until a successful login
        librarian_id = input("Enter your librarian ID: ")
        password = input("Enter your password: ")

        if librarian_id in librarians:
            stored_hashed_password = librarians[librarian_id]["password"]  # Get the hashed password
            if bcrypt.checkpw(password.encode('utf-8'), stored_hashed_password.encode('utf-8')):  # Verify the entered password
                librarian_name = librarians[librarian_id]["name"]
                print(f"Login successful! Welcome, {librarian_name}.")
                break
            else:
                print("Incorrect password. Please try again.")
        else:
            print("Invalid librarian ID. Please try again.")


def librarian_logout():
    print("Logged out successfully!")


member_id = None  # Initialize member_id to None, indicating no member is currently logged in
def member_login():
    library_data = read_json()
    members = library_data["members"]  # Access the "members" section of the library data

    global member_id  # Declare member_id as a global variable to store the logged-in member's ID
    while True:  # Loop until a successful login
        member_id = input("Enter your member ID: ")
        password = input("Enter your password: ")

        if member_id in members:
            stored_hashed_password = members[member_id]["password"]  # Get the hashed password
            if bcrypt.checkpw(password.encode('utf-8'), stored_hashed_password.encode('utf-8')):  # Verify the entered password
                member_name = members[member_id]["name"]  # Get the librarian's name
                print(f"Login successful! Welcome, {member_name}.")   # Display the name in the welcome message
                break
            else:
                print("Incorrect password. Please try again.")  # If the password doesn't match
                member_id = None  # Reset the member_id since login failed
        else:
            print("Invalid ID or password. Please try again.\n")


def member_logout():
    print("Logged out successfully!")


def calculate_overdue_fee(due_date):
    today = datetime.date.today()
    due_date = datetime.datetime.strptime(due_date, "%Y-%m-%d").date()   # Convert the due_date string to a date object
    overdue_days = (today - due_date).days

    if overdue_days <= 0:
        return 0
    # Define fee structure
    if overdue_days <= 5:
        return 2.00 + (overdue_days - 1)  # 2.00 for the first day, then 1.00 for each additional day
    else:
        return 10.00  # Flat fee for more than 5 days


# Function to view loaned books for the logged-in member
def view_loaned_books():
    library_data = read_json()
    global member_id  # Use the global member_id variable

    # Check if a member is logged in
    if member_id is None:
        print("Error: No member is logged in.")
        return

    # Retrieve loaned books for the member
    loaned_books = library_data.get("loaned_books", {}).get(member_id, [])

    print("Currently Loaned Books:")
    if loaned_books:
        for book in loaned_books:
            overdue_fees = calculate_overdue_fee(book["due_date"])  # Calculate overdue fee
            print(f"Title: {book['title']}, Loan Date: {book['loan_date']}, Due Date: {book['due_date']}, Overdue Fees: RM{overdue_fees:.2f}")
    else:
        print("No books are currently loaned out to you.")
    print()


def update_profile():
    library_data = read_json()
    members = library_data["members"]
    global member_id
    if member_id is None:
        print("Error: No member logged in.")
        return

    # Get the current details of the member
    member_details = members.get(member_id)
    print("\nCurrent Profile Information:")
    print(f"Name: {member_details['name']}")

    # Prompt for new details
    new_name = input("Enter new name (or press Enter to keep current): ")
    new_password = input("Enter new password (or press Enter to keep current): ")

    # Update details only if new values are provided
    if new_name:
        member_details['name'] = new_name
    if new_password:
        hashed_password = bcrypt.hashpw(new_password.encode('utf-8'), bcrypt.gensalt())
        member_details['password'] = hashed_password.decode('utf-8')  # Store the hashed password as a string

    write_json(library_data)

    print("\nProfile updated successfully!")
    print("Updated Profile Information:")
    print(f"Name: {member_details['name']}")


def search_books():
    library_data = read_json()
    books = library_data["books"]
    search_query = input("Enter the title or author of the book to search: ")

    print("Search Results:")
    found_books = False
    for book_id, details in books.items():
        if search_query.lower() in details["title"].lower() or search_query.lower() in details["author"].lower():
            found_books = True
            availability = "Available" if details["available"] else "Not Available"
            print(f"Book ID: {book_id}, Title: {details['title']}, Author: {details['author']}, Year: {details['year']}, Status: {availability}")

    if not found_books:
        print("No matching books found.")
    print()


def pay_overdue_fees():
    library_data = read_json()
    global member_id

    if member_id is None:
        print("Error: No member is logged in.")
        return

    loaned_books = library_data.get("loaned_books", {}).get(member_id, [])

    # Calculate total overdue fees directly from "overdue_fees"
    total_overdue_fees = sum(book.get("overdue_fees", 0) for book in loaned_books)

    if total_overdue_fees == 0:
        print("You have no overdue fees to pay.")
        return

    # Display the total overdue fees to the user
    print(f"Total overdue fees to pay: RM{total_overdue_fees:.2f}")

    # Clear overdue fees by setting "overdue_fees" to 0 for each book
    for book in loaned_books:
        book["overdue_fees"] = 0

    # Save changes to JSON
    library_data["loaned_books"][member_id] = loaned_books
    with open('library_data.json', 'w') as file:
        json.dump(library_data, file, indent=4)

    print("All overdue fees have been cleared.")


# Main function
def main():

    while True:
        print("\nMain Menu:")
        print("1. Admin Login")
        print("2. Librarian Login")
        print("3. Member Login")
        print("4. Exit")
        option = input("Choose an option: ")

        if option == "1":
            login()
            while True:
                print("\nAdmin Menu")
                print("1. Add Member")
                print("2. View Members")
                print("3. Search Member")
                print("4. Edit Member")
                print("5. Remove Member")
                print("6. Add Librarian")
                print("7. View Librarian")
                print("8. Search Librarian")
                print("9. Edit Librarian")
                print("10. Remove Librarian")
                print("11. Logout")
                choice = input("Select an option: ")

                if choice == "1":
                    add_member()
                elif choice == "2":
                    view_members()
                elif choice == "3":
                    search_member()
                elif choice == "4":
                    edit_member()
                elif choice == "5":
                    remove_member()
                elif choice == "6":
                    add_librarian()
                elif choice == "7":
                    view_librarians()
                elif choice == "8":
                    search_librarian()
                elif choice == "9":
                    edit_librarian()
                elif choice == "10":
                    remove_librarian()
                elif choice == "11":
                    logout()
                    break
                else:
                    print("Invalid option, try again.\n")

        if option == "2":
            librarian_login()
            while True:
                print("\nLibrarian Menu")
                print("1. Add New Book")
                print("2. View All Books")
                print("3. Search Book")
                print("4. Edit Book Information")
                print("5. Remove Book")
                print("6. Perform Loan")
                print("7. Return Book")
                print("8. Logout")
                choice = input("Select an option: ")

                if choice == "1":
                    add_book()
                elif choice == "2":
                    view_books()
                elif choice == "3":
                    search_book()
                elif choice == "4":
                    edit_book()
                elif choice == "5":
                    remove_book()
                elif choice == "6":
                    perform_loan()
                elif choice == "7":
                    return_book()
                elif choice == "8":
                    librarian_logout()
                    break
                else:
                    print("Invalid option, try again.\n")

        if option == "3":
            member_login()
            while True:
                print("\nLibrary Member Menu")
                print("1. View Current Loaned Books")
                print("2. Update Profile Information")
                print("3. Search Book Catalogues")
                print("4. Pay Overdue Fees")
                print("5. Logout")
                choice = input("Select an option: ")

                if choice == "1":
                    view_loaned_books()
                elif choice == "2":
                    update_profile()
                elif choice == "3":
                    search_books()
                elif choice == "4":
                    pay_overdue_fees()
                elif choice == "5":
                    member_logout()
                    break
                else:
                    print("Invalid option, try again.\n")

        if option == "4":
            print("Exiting System...")
            exit()

if __name__ == "__main__":
    main()
