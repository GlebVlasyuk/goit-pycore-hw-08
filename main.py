import pickle
from models import AddressBook, Field, Name, Phone, Record


DATA_FILE = "addressbook.pkl"


def save_data(book, filename=DATA_FILE):
    with open(filename, "wb") as file:
        pickle.dump(book, file)


def load_data(filename=DATA_FILE):
    try:
        with open(filename, "rb") as file:
            return pickle.load(file)
    except FileNotFoundError:
        return AddressBook()


def parse_input(user_input):
    command, *args = user_input.split()
    command = command.lower()
    return command, args


def add_contact(args, book):
    if len(args) != 2:
        return "Use: add <name> <phone>"

    name, phone = args
    record = book.find(name)

    try:
        if record is None:
            record = Record(name)
            record.add_phone(phone)
            book.add_record(record)
            return "Contact added."

        record.add_phone(phone)
        return "Phone added to existing contact."
    except ValueError as error:
        return str(error)


def change_contact(args, book):
    if len(args) != 3:
        return "Use: change <name> <old_phone> <new_phone>"

    name, old_phone, new_phone = args
    record = book.find(name)
    if record is None:
        return "Contact not found."

    try:
        if record.edit_phone(old_phone, new_phone):
            return "Phone updated."
        return "Old phone number not found."
    except ValueError as error:
        return str(error)


def show_phone(args, book):
    if len(args) != 1:
        return "Use: phone <name>"

    name = args[0]
    record = book.find(name)
    if record is None:
        return "Contact not found."

    phones = ", ".join(phone.value for phone in record.phones)
    return phones if phones else "No phones for this contact."


def show_all(book):
    if not book.data:
        return "Address book is empty."
    return "\n".join(str(record) for record in book.data.values())


def main():
    book = load_data()
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ").strip()
        if not user_input:
            continue

        command, args = parse_input(user_input)

        if command in ("close", "exit"):
            save_data(book)
            print("Good bye!")
            break
        if command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, book))
        elif command == "change":
            print(change_contact(args, book))
        elif command == "phone":
            print(show_phone(args, book))
        elif command == "all":
            print(show_all(book))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
