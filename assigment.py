import sqlite3

def create_table():
    conn = sqlite3.connect("finance.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS records (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        amount REAL NOT NULL,
        type TEXT NOT NULL,
        category TEXT NOT NULL,
        date TEXT NOT NULL,
        notes TEXT
    )
    """)

    conn.commit()
    conn.close()


def add_record():
    amount = float(input("Enter amount: "))
    record_type = input("Enter type (income/expense): ")
    category = input("Enter category: ")
    date = input("Enter date (YYYY-MM-DD): ")
    notes = input("Enter notes: ")

    conn = sqlite3.connect("finance.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO records (amount, type, category, date, notes)
    VALUES (?, ?, ?, ?, ?)
    """, (amount, record_type, category, date, notes))

    conn.commit()
    conn.close()

    print("Record added successfully!")


def view_records():
    conn = sqlite3.connect("finance.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM records")
    rows = cursor.fetchall()

    conn.close()

    if not rows:
        print("No records found.")
    else:
        print("\nAll Records:")
        for row in rows:
            print(row)


def update_record():
    record_id = int(input("Enter record ID to update: "))

    conn = sqlite3.connect("finance.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM records WHERE id = ?", (record_id,))
    row = cursor.fetchone()

    if row is None:
        print("Record not found.")
        conn.close()
        return

    amount = float(input("Enter new amount: "))
    record_type = input("Enter new type (income/expense): ")
    category = input("Enter new category: ")
    date = input("Enter new date (YYYY-MM-DD): ")
    notes = input("Enter new notes: ")

    cursor.execute("""
    UPDATE records
    SET amount = ?, type = ?, category = ?, date = ?, notes = ?
    WHERE id = ?
    """, (amount, record_type, category, date, notes, record_id))

    conn.commit()
    conn.close()

    print("Record updated successfully!")


def delete_record():
    record_id = int(input("Enter record ID to delete: "))

    conn = sqlite3.connect("finance.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM records WHERE id = ?", (record_id,))
    row = cursor.fetchone()

    if row is None:
        print("Record not found.")
    else:
        cursor.execute("DELETE FROM records WHERE id = ?", (record_id,))
        conn.commit()
        print("Record deleted successfully!")

    conn.close()


def filter_records():
    print("\nFilter by:")
    print("1. Type")
    print("2. Category")
    print("3. Date")

    choice = input("Enter your choice: ")

    conn = sqlite3.connect("finance.db")
    cursor = conn.cursor()

    if choice == "1":
        record_type = input("Enter type (income/expense): ")
        cursor.execute("SELECT * FROM records WHERE type = ?", (record_type,))
    elif choice == "2":
        category = input("Enter category: ")
        cursor.execute("SELECT * FROM records WHERE category = ?", (category,))
    elif choice == "3":
        date = input("Enter date (YYYY-MM-DD): ")
        cursor.execute("SELECT * FROM records WHERE date = ?", (date,))
    else:
        print("Invalid choice.")
        conn.close()
        return

    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("No matching records found.")
    else:
        print("\nFiltered Records:")
        for row in rows:
            print(row)


def main():
    create_table()

    while True:
        print("\n--- Finance Tracker ---")
        print("1. Add Record")
        print("2. View Records")
        print("3. Update Record")
        print("4. Delete Record")
        print("5. Filter Records")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_record()
        elif choice == "2":
            view_records()
        elif choice == "3":
            update_record()
        elif choice == "4":
            delete_record()
        elif choice == "5":
            filter_records()
        elif choice == "6":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Please try again.")


main()
