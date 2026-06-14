import mysql.connector
import os
def get_connection():  
    try:
        # Connect to the database
        conn = mysql.connector.connect(
            host="localhost",
            port=3306,
            user="root",
            password="your_password",
            database="institute_db"
        )
        return conn
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

def register_students(): 
    print("\n-- register students --")
    student_name = input("Enter the Student Name: ").strip()
    email = input("Enter the email: ").strip()
    Course_name = input("Enter the course Name: ").strip()
    image_path = input("Enter the image_path (or drag file here): ").strip().strip('"')
    
    if not student_name or not email or not Course_name or not image_path:
        print("Error! All fields should be filled. Registration cancelled..")
        return
        
    try:
        with open(image_path, "rb") as file:
            binary_image_data = file.read()
            
        # 2. Local Import & Conversion to a Base64 text string (Using ASCII)
        import base64
        base64_string = base64.b64encode(binary_image_data).decode('ascii')
        
    except FileNotFoundError:
        print(f"[Error] The file '{image_path}' was not found..")
        return
    except Exception as e:
        print(f"[Error] Failed to read or encode the image file : {e}")
        return
        
    conn = get_connection()
    if conn is None:
        print("[Error] could not connect to database...")
        return
        
    try:
        cursor = conn.cursor()
        query = """ INSERT INTO students (name, email, course, profile_picture) VALUES (%s, %s, %s, %s) """
        cursor.execute(query, (student_name, email, Course_name, base64_string))
        conn.commit()
        print(f"[Success] Student '{student_name}' registration is done with ID: {cursor.lastrowid}")
        
    except Exception as e:
        if hasattr(e, 'errno') and e.errno == 1062:
            print(f"[Error] Registration failed. The email '{email}' is already registered.")
        else:
            print(f"[Error] Database operation failed: {e}")
    finally:
            cursor.close()
            conn.close()

# --- Feature 2: View All Students ---
def view_all_students():
    print("\n-- View All Students --")
    conn = get_connection()
    if conn is None:
        print("[Error] Could not connect to database...")
        return

    try:
        cursor = conn.cursor()
        query = "SELECT student_id, name, email, course FROM students"
        cursor.execute(query)
        records = cursor.fetchall()

        if not records:
            print("No student records found in the portal.")
            return

        print("-" * 75)
        print(f"{'ID':<5} | {'Name':<20} | {'Email':<25} | {'Course':<20}")
        print("-" * 75)
        for row in records:
            print(f"{row[0]:<5} | {row[1]:<20} | {row[2]:<25} | {row[3]:<20}")
        print("-" * 75)

    except Exception as e:
        print(f"[Error] Failed to fetch data: {e}")
    finally:
        cursor.close()
        conn.close()

# --- Feature 3: Search Student by ID ---
def search_student():
    print("\n-- Search Student --")
    student_id = input("Enter Student ID to search: ").strip()
    
    if not student_id.isdigit():
        print("[Error] Invalid ID format. Student ID must be a numeric integer.")
        return

    conn = get_connection()
    if conn is None:
        print("[Error] Could not connect to database...")
        return

    try:
        cursor = conn.cursor()
        query = "SELECT name, email, course FROM students WHERE student_id = %s"
        cursor.execute(query, (int(student_id),))
        record = cursor.fetchone()

        if record:
            print("\n--- Student Record Found ---")
            print(f"Name:   {record[0]}")
            print(f"Email:  {record[1]}")
            print(f"Course: {record[2]}")
        else:
            print(f"[Notice] No student found with ID: {student_id}")

    except Exception as e:
        print(f"[Error] Database query failed: {e}")
    finally:
        cursor.close()
        conn.close()

# --- Feature 4: Restore Profile Picture ---
def restore_profile_picture():
    print("\n-- Restore Profile Picture --")
    student_id = input("Enter Student ID to retrieve picture for: ").strip()

    if not student_id.isdigit():
        print("[Error] Invalid ID format.")
        return

    conn = get_connection()
    if conn is None:
        print("[Error] Could not connect to database...")
        return

    try:
        cursor = conn.cursor()
        query = "SELECT name, profile_picture FROM students WHERE student_id = %s"
        cursor.execute(query, (int(student_id),))
        record = cursor.fetchone()

        if not record:
            print(f"[Notice] No student found with ID: {student_id}")
            return

        student_name = record[0]
        stored_base64_string = record[1]

        # Local Import & Decode Base64 data directly (Using ASCII fallback)
        import base64
        if isinstance(stored_base64_string, bytes):
            stored_base64_string = stored_base64_string.decode('ascii')

        decoded_binary_data = base64.b64decode(stored_base64_string)

        # File Handling: Recreate the original image file using 'wb'
        safe_name = "".join(x for x in student_name if x.isalnum()).lower()
        output_filename = f"restored_{student_id}_{safe_name}.jpeg"

        with open(output_filename, "wb") as file:
            file.write(decoded_binary_data)
        
        print("\n[Success] Profile picture decoded and extracted successfully!")
        print(f"Saved in project folder as: '{output_filename}'")

    except Exception as e:
        print(f"[Error] Failed to restore image file: {e}")
    finally:
         cursor.close()
         conn.close()

# ---  Update Student Details ---
def update_student():
    print("\n-- Update Student Details --")
    student_id = input("Enter Student ID to update: ").strip()

    if not student_id.isdigit():
        print("[Error] Invalid ID format.")
        return

    conn = get_connection()
    if conn is None:
        return

    try:
        cursor = conn.cursor()
        cursor.execute("SELECT name, email, course FROM students WHERE student_id = %s", (int(student_id),))
        record = cursor.fetchone()

        if not record:
            print(f"[Notice] No student found with ID: {student_id}")
            return

        print(f"\nCurrent Details -> Name: {record[0]} | Email: {record[1]} | Course: {record[2]}")
        print("Leave field empty and press Enter to keep current values.")

        new_name = input(f"Enter new name [{record[0]}]: ").strip() or record[0]
        new_email = input(f"Enter new email [{record[1]}]: ").strip() or record[1]
        new_course = input(f"Enter new course [{record[2]}]: ").strip() or record[2]

        update_query = """ UPDATE students SET name = %s, email = %s, course = %s WHERE student_id = %s """
        cursor.execute(update_query, (new_name, new_email, new_course, int(student_id)))
        conn.commit()
        print("\n[Success] Student record updated successfully!")

    except Exception as e:
        if hasattr(e, 'errno') and e.errno == 1062:
            print(f"[Error] Update failed. The email '{new_email}' is already in use by someone else.")
        else:
            print(f"[Error] Database update error: {e}")
    finally:
        cursor.close()
        conn.close()

# ---  Delete Student Record ---
def delete_student():
    print("\n-- Delete Student Record --")
    student_id = input("Enter Student ID to delete: ").strip()

    if not student_id.isdigit():
        print("[Error] Invalid ID format.")
        return

    conn = get_connection()
    if conn is None:
        return

    try:
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM students WHERE student_id = %s", (int(student_id),))
        record = cursor.fetchone()

        if not record:
            print(f"[Notice] No student found with ID: {student_id}")
            return

        confirm = input(f"Are you sure you want to delete '{record[0]}' permanently? (yes/no): ").strip().lower()
        if confirm == 'yes':
            cursor.execute("DELETE FROM students WHERE student_id = %s", (int(student_id),))
            conn.commit()
            print(f"\n[Success] Student record with ID {student_id} deleted permanently.")
        else:
            print("\nDeletion cancelled.")

    except Exception as e:
        print(f"[Error] Database deletion error: {e}")
    finally:
        cursor.close()
        conn.close()

def main_menu():
    while True:
        print("\n========================================")
        print("      STUDENT REGISTRATION PORTAL       ")
        print("========================================")
        print("1. Register Student")
        print("2. View All Students")
        print("3. Search Student by ID")
        print("4. Restore Profile Picture")
        print("5. Update Student Details ")
        print("6. Delete Student Record ")
        print("7. Exit")
        print("========================================")
        
        choice = input("Select an option (1-7): ").strip()

        if choice == '1':
            register_students()
        elif choice == '2':
            view_all_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            restore_profile_picture()
        elif choice == '5':
            update_student()
        elif choice == '6':
            delete_student()
        elif choice == '7':
            print("\nThank you for using the Student Registration Portal. Goodbye!")
            break
        else:
            print("\n[Error] Invalid selection. Please enter a number between 1 and 7.")

if __name__ == "__main__":
    main_menu()