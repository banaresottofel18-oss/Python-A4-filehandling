import csv
import os

FILENAME = "records.csv"

# Load records
def load_records():
    records = []
    if os.path.exists(FILENAME):
        with open(FILENAME, mode="r", newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                records.append(row)
    else:
        with open(FILENAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Name", "Age"])  # header
    return records

# Save records
def save_records(records):
    with open(FILENAME, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Name", "Age"])  # header
        writer.writerows(records)

# Generate next ID
def generate_id(records):
    if not records:
        return 1
    return int(records[-1][0]) + 1

# Display records
def display_records(records):
    if not records:
        print("No records found.")
    else:
        print("\nID | Name | Age")
        for record in records:
            print(f"{record[0]} | {record[1]} | {record[2]}")

# Add record
def add_record(records):
    name = input("Enter stdent name: ")
    age = input("Enter age: ")
    new_id = generate_id(records)
    records.append([str(new_id), name, age])
    save_records(records)
    print("Record added!")

# Update record
def update_record(records):
    display_records(records)
    record_id = input("Enter ID to update: ")

    for record in records:
        if record[0] == record_id:
            record[1] = input("New name: ")
            record[2] = input("New age: ")
            save_records(records)
            print("Record updated!")
            return

    print("Record not found.")

# Delete record
def delete_record(records):
    display_records(records)
    record_id = input("Enter ID to delete: ")

    for record in records:
        if record[0] == record_id:
            records.remove(record)
            save_records(records)
            print("Record deleted!")
            return

    print("Record not found.")

# Main menu
def main():
    records = load_records()

    while True:
        print("\nMenu:")
        print("1. Add Record")
        print("2. View Records")
        print("3. Update Record")
        print("4. Delete Record")
        print("5. Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_record(records)
        elif choice == "2":
            display_records(records)
        elif choice == "3":
            update_record(records)
        elif choice == "4":
            delete_record(records)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

main()